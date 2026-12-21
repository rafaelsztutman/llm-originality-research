"""Model clients behind one interface, with a disk cache so runs are resumable.

Client specs:
    ollama:<model>     local model through the Ollama HTTP API
    claude:<model>     frontier model through the `claude` CLI and the subscription login
    manual:<label>     prompts written to data/manual/out, replies read from data/manual/in
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import sqlite3
import subprocess
import tempfile
from pathlib import Path

import httpx
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
CACHE_PATH = ROOT / "data" / "cache" / "calls.sqlite"
USAGE_LOG = ROOT / "data" / "cache" / "claude_usage.jsonl"
MANUAL_OUT = ROOT / "data" / "manual" / "out"
MANUAL_IN = ROOT / "data" / "manual" / "in"
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")
EMBED_MODEL = "qwen3-embedding:0.6b"

# How each local model's reasoning output is handled, found by probing:
# qwen3:4b leaks reasoning into the answer unless thinking is on; gpt-oss only
# accepts levels; qwen3.6 answers cleanly with thinking off.
THINK = {"qwen3:4b": True, "gpt-oss:20b": "low", "qwen3.6:35b-a3b": False}
THINK_HEADROOM = 3000  # extra tokens allowed for reasoning when thinking is on

MINIMAL_SYSTEM = "You are a helpful assistant. Answer the request directly."


class Pending(Exception):
    """A manual reply has not been supplied yet."""


class QuotaPause(Exception):
    """The subscription limit was hit; rerun later to continue."""


class EmptyReply(Exception):
    pass


# ---------------------------------------------------------------- cache

def _db() -> sqlite3.Connection:
    CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(CACHE_PATH)
    db.execute("CREATE TABLE IF NOT EXISTS calls (key TEXT PRIMARY KEY, reply TEXT)")
    db.execute("CREATE TABLE IF NOT EXISTS embeds (key TEXT PRIMARY KEY, vec BLOB)")
    return db


def _key(*parts) -> str:
    return hashlib.sha256(json.dumps(parts, sort_keys=True).encode()).hexdigest()


class _Cached:
    """Shared caching: a call is identified by client, prompt, system, seed and settings."""

    name: str
    use_cache = True

    def generate(self, prompt, system=None, seed=0, temperature=0.8, max_tokens=400, schema=None) -> str:
        key = _key(self.name, prompt, system, seed, temperature, max_tokens, schema)
        db = _db()
        if self.use_cache:
            row = db.execute("SELECT reply FROM calls WHERE key=?", (key,)).fetchone()
            if row:
                return row[0]
        reply = self._generate(prompt, system, seed, temperature, max_tokens, schema, key)
        db.execute("INSERT OR REPLACE INTO calls VALUES (?, ?)", (key, reply))
        db.commit()
        return reply


# ---------------------------------------------------------------- clients

class OllamaClient(_Cached):
    def __init__(self, model: str):
        self.model = model
        self.name = f"ollama:{model}"

    def _generate(self, prompt, system, seed, temperature, max_tokens, schema, key) -> str:
        think = THINK.get(self.model, False)
        messages = ([{"role": "system", "content": system}] if system else []) + [
            {"role": "user", "content": prompt}
        ]
        body = {
            "model": self.model,
            "stream": False,
            "think": think,
            "messages": messages,
            "options": {
                "seed": seed,
                "temperature": temperature,
                "num_predict": max_tokens + (THINK_HEADROOM if think else 0),
            },
        }
        if schema:
            body["format"] = schema
        # A thinking model can spend its whole budget on reasoning and return no
        # answer. Retry with more room before giving up, so that hard prompts are
        # not silently dropped from a run.
        for extra in (0, 3 * THINK_HEADROOM) if think else (0,):
            body["options"]["num_predict"] += extra
            r = httpx.post(f"{OLLAMA_URL}/api/chat", json=body, timeout=1800)
            r.raise_for_status()
            text = (r.json()["message"].get("content") or "").strip()
            if text:
                return text
        raise EmptyReply(f"{self.name} returned no answer (seed {seed})")

    def others_loaded(self) -> list[str]:
        """Other models the server has in memory, i.e. another job is using it. Loading
        this one next to them can exhaust GPU memory, after which the server answers
        every request with an empty reply until the model is reloaded."""
        r = httpx.get(f"{OLLAMA_URL}/api/ps", timeout=30)
        r.raise_for_status()
        return [m["name"] for m in r.json().get("models", []) if m["name"] != self.model]


class ClaudeCliClient(_Cached):
    """One fresh `claude -p` process per call, on the subscription login.

    There is no seed or temperature on this route: `seed` only distinguishes
    independent samples in the cache.
    """

    def __init__(self, model: str):
        self.model = model
        self.name = f"claude:{model}"

    def _generate(self, prompt, system, seed, temperature, max_tokens, schema, key) -> str:
        cmd = [
            "claude", "-p", prompt,
            "--model", self.model,
            "--system-prompt", system or MINIMAL_SYSTEM,
            "--tools", "",
            "--safe-mode", "--strict-mcp-config", "--disable-slash-commands",
            "--no-session-persistence",
            "--output-format", "json",
        ]
        # -p always uses an API key when one is set, which would bill the API.
        env = {k: v for k, v in os.environ.items() if k != "ANTHROPIC_API_KEY"}
        for attempt in (1, 2):
            with tempfile.TemporaryDirectory() as cwd:
                p = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=cwd, timeout=600)
            out = (p.stdout or "").strip()
            # The model now and then declines a harmless puzzle (seen once in about 3,400
            # calls). There is no seed, so asking again is simply a fresh sample.
            if '"stop_reason":"refusal"' not in out.replace(" ", ""):
                break
        else:
            raise EmptyReply(f"{self.name} declined to answer twice")
        low = (out + p.stderr).lower()
        if "usage limit" in low or "rate limit" in low or "limit reached" in low:
            raise QuotaPause(out or p.stderr)
        if p.returncode != 0:
            raise RuntimeError(f"claude exited {p.returncode}: {p.stderr[:500] or out[:500]}")
        data = json.loads(out)
        if data.get("is_error"):
            raise RuntimeError(f"claude error: {str(data.get('result'))[:500]}")
        # what each call consumed, so that a batch's draw on the subscription can be added up
        u = data.get("usage") or {}
        with USAGE_LOG.open("a") as f:
            f.write(json.dumps({
                "model": self.model, "cost_usd_list": data.get("total_cost_usd"),
                "input": (u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0)
                + (u.get("cache_read_input_tokens") or 0),
                "output": u.get("output_tokens"),
                "thinking": (u.get("output_tokens_details") or {}).get("thinking_tokens"),
                "ms": data.get("duration_ms"),
            }) + "\n")
        text = (data.get("result") or "").strip()
        if not text:
            raise EmptyReply(f"{self.name} returned no answer")
        return text


class ManualBatchClient(_Cached):
    """Writes each prompt to a file for the user to run by hand in a fresh session."""

    def __init__(self, label: str):
        self.name = f"manual:{label}"

    def _generate(self, prompt, system, seed, temperature, max_tokens, schema, key) -> str:
        MANUAL_OUT.mkdir(parents=True, exist_ok=True)
        MANUAL_IN.mkdir(parents=True, exist_ok=True)
        reply_file = MANUAL_IN / f"{key[:16]}.txt"
        if reply_file.exists() and reply_file.read_text().strip():
            return reply_file.read_text().strip()
        (MANUAL_OUT / f"{key[:16]}.txt").write_text(prompt)
        raise Pending(f"paste the reply to {MANUAL_OUT / (key[:16] + '.txt')} into {reply_file}")


def get_client(spec: str):
    kind, _, rest = spec.partition(":")
    if kind == "ollama":
        return OllamaClient(rest)
    if kind == "claude":
        return ClaudeCliClient(rest)
    if kind == "manual":
        return ManualBatchClient(rest)
    raise ValueError(f"unknown client spec: {spec}")


# ---------------------------------------------------------------- embeddings

def embed(texts: list[str], model: str = EMBED_MODEL) -> np.ndarray:
    """Unit-length embeddings, one row per text, cached per text."""
    db = _db()
    keys = [_key("embed", model, t) for t in texts]
    found = {}
    for k in set(keys):
        row = db.execute("SELECT vec FROM embeds WHERE key=?", (k,)).fetchone()
        if row:
            found[k] = np.frombuffer(row[0], dtype=np.float32)
    missing = [(k, t) for k, t in dict(zip(keys, texts)).items() if k not in found]
    for i in range(0, len(missing), 32):
        chunk = missing[i : i + 32]
        r = httpx.post(f"{OLLAMA_URL}/api/embed", json={"model": model, "input": [t for _, t in chunk]}, timeout=600)
        r.raise_for_status()
        for (k, _), vec in zip(chunk, r.json()["embeddings"]):
            v = np.asarray(vec, dtype=np.float32)
            v = v / np.linalg.norm(v)
            found[k] = v
            db.execute("INSERT OR REPLACE INTO embeds VALUES (?, ?)", (k, v.tobytes()))
        db.commit()
    return np.stack([found[k] for k in keys])


# ---------------------------------------------------------------- call context

class Ctx:
    """What a mechanism gets: a way to ask the model, a seeded RNG, and a call count."""

    def __init__(self, client, seed: int, temperature: float = 0.8, sample: int = 0):
        self.client = client
        self.seed = seed
        self.sample = sample  # which numbered sample this is, for reusing another arm's answer
        self.temperature = temperature
        self.rng = random.Random(seed)
        self.calls = 0
        self.trace: list[dict] = []

    def ask(self, prompt: str, system: str | None = None, max_tokens: int = 400) -> str:
        self.calls += 1
        reply = self.client.generate(
            prompt, system=system, seed=(self.seed + self.calls) % 2**31,
            temperature=self.temperature, max_tokens=max_tokens,
        )
        self.trace.append({"prompt": prompt, "reply": reply})
        return reply


def stable_seed(*parts) -> int:
    return int(_key(*parts)[:8], 16) % (2**31 - 1000)
