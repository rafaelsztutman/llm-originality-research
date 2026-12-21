"""Value: an LLM judge with a fixed rubric, blind to which mechanism wrote the answer."""
from __future__ import annotations

import json

JUDGE_MODEL = "ollama:qwen3.6:35b-a3b"

RUBRIC = """You are rating one answer to a brief. Rate it on three scales from 1 to 5.

fit: does it answer the brief and respect its constraints? 1 = ignores or breaks the brief, 5 = fully answers it.
coherence: is it intelligible and internally consistent? 1 = nonsense or self-contradiction, 5 = clear and consistent.
worth: would a thoughtful person consider it worth developing further? 1 = pointless or unworkable, 5 = clearly worth developing.

Do not reward or penalise the answer for being unusual or for being familiar. Rate only the three scales.

Brief: {brief}

Answer: {answer}

Give a reason of at most 25 words, then the three scores."""

SCHEMA = {
    "type": "object",
    "properties": {
        "reason": {"type": "string"},
        "fit": {"type": "integer", "minimum": 1, "maximum": 5},
        "coherence": {"type": "integer", "minimum": 1, "maximum": 5},
        "worth": {"type": "integer", "minimum": 1, "maximum": 5},
    },
    "required": ["reason", "fit", "coherence", "worth"],
}


def judge(client, brief: str, answer: str) -> dict:
    """Returns fit, coherence, worth, value (their mean) and gate (fit and coherence both >= 3)."""
    raw = client.generate(
        RUBRIC.format(brief=brief, answer=answer), seed=0, temperature=0.0, max_tokens=200, schema=SCHEMA
    )
    s = json.loads(raw)
    scores = {k: max(1, min(5, int(s[k]))) for k in ("fit", "coherence", "worth")}
    scores["value"] = sum(scores.values()) / 3
    scores["gate"] = scores["fit"] >= 3 and scores["coherence"] >= 3
    scores["reason"] = s.get("reason", "")
    return scores
