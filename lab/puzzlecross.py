"""Pilot 20a and its full run: the open-list arms on the earlier project's program-checked puzzles.

Each prompt is the earlier project's puzzle brief (task prompt, blank line, format line, exactly as its
engine/tasks.py builds it), then a blank line, then the arm text. Arms that show drafts use that model's
plain answers (samples 0, 1, 2 by default) from the earlier project's run files, as bare answer text.
Calls go through `claude -p` exactly as the earlier project's engine/models.py makes them (same system
prompt and flags, ANTHROPIC_API_KEY removed, a fresh empty working folder), plus a per-call
`--max-budget-usd`. Calls run one at a time. A refusal or error is recorded as a result and never retried
or reworded. Model output is never executed: only the earlier project's checkers read it.

The earlier project is read-only. This script imports its modules with bytecode writing off and calls its
checker functions in-process; it never runs `python -m engine.puzzles`, which writes next to its input.

The earlier project is looked for in `first-study/` beside `lab/`, or in the folder named by the
FIRST_STUDY environment variable. Run with a Python that has its dependencies (pyyaml, httpx, numpy; see
its pyproject.toml), for example its own interpreter:
  E=first-study/.venv/bin/python
  "$E" -B lab/puzzlecross.py test
  "$E" -B lab/puzzlecross.py run pilot20a --puzzles p10,p18 --models sonnet,opus \
        --arms beat,exclude,keep,critic --samples 0 --max-cost 1.5 --call-budget 0.5
  "$E" -B lab/puzzlecross.py score pilot20a

Resume: rerunning `run` with the same output name skips ids already in results/<name>.jsonl.
The cost cap counts every row already in that file, so it is a cap on the file's total.
Chain arms (critic_chain, beat_chain) list this file's earlier answers of the same puzzle, model and arm
(samples below the current one); sample 0 of a chain arm is the plain critic or beat prompt.
"""
import sys

sys.dont_write_bytecode = True  # never write __pycache__ into the earlier project

import argparse  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import subprocess  # noqa: E402
import tempfile  # noqa: E402
import time  # noqa: E402

LAB = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(LAB)
RESULTS = os.path.join(ROOT, "results")
EARLIER = os.environ.get("FIRST_STUDY") or os.path.join(ROOT, "first-study")
sys.path.insert(0, LAB)
sys.path.insert(0, EARLIER)

from engine import puzzles as P  # noqa: E402  (earlier project: checkers, read-only use)
from engine.models import MINIMAL_SYSTEM  # noqa: E402
from engine.tasks import load_tasks  # noqa: E402
from openlist import BEAT_CHAIN, CRITIC, CRITIC_CHAIN, KEEP  # noqa: E402

MODELS = {"sonnet": "claude-sonnet-5-5", "opus": "claude-opus-5-5"}
PLAIN = {  # the earlier project's plain answers, 10 per puzzle
    "sonnet": os.path.join(EARLIER, "data/runs/puzzles_sonnet.snap.jsonl"),
    "opus": os.path.join(EARLIER, "data/runs/puzzles_opus.jsonl"),
}
PUZZLES = [f"p{i}" for i in range(10, 21)]

# verbatim from the pilot 20a brief (identical to lab/openlist.py's BEAT and EXCLUDE; `test` checks this)
BEAT = ("Other attempts at this request produced these answers:\n\nAttempt 1:\n{d1}\n\nAttempt 2:\n{d2}\n\n"
        "Attempt 3:\n{d3}\n\nGive an answer that beats all of them, not only by small adjustments. It must still "
        "fully meet what was asked.\n\nReply with your final answer only.")
EXCLUDE = ("Other attempts at this request produced these answers:\n\nAttempt 1:\n{d1}\n\nAttempt 2:\n{d2}\n\n"
           "Attempt 3:\n{d3}\n\nGive an answer whose items all differ from these. It must still fully meet what was "
           "asked.\n\nReply with your final answer only.")
# Batch 22: the bare instruction of batch 21a, word for word, as a control for the critic on the puzzles.
UNUSUAL = "Give unusual answers that most people would not think of.\n\nReply with your final answer only."
DRAFT_ARMS = ("beat", "exclude", "beat_chain")
CHAIN_ARMS = ("critic_chain", "beat_chain")
# Opus p20 plain sample 1 is empty, so its drafts are samples 0, 2 and 3 (agreed with the user, 8 December 2026).
DRAFT_OVERRIDE = {("p20", "opus"): (0, 2, 3)}
ARMS = ("plain", "beat", "exclude", "keep", "critic", "unusual") + CHAIN_ARMS


# ---------------------------------------------------------------- inputs

def briefs():
    return {t.id: t.brief for t in load_tasks("puzzles")}


def plain_rows(model):
    """The earlier project's plain (baseline) rows for one model."""
    spec = f"claude:{MODELS[model]}"
    with open(PLAIN[model]) as f:
        rows = [json.loads(line) for line in f if line.strip()]
    return [r for r in rows if r["mechanism"] == "baseline" and r["model"] == spec]


def drafts_for(puzzle, model, samples=(0, 1, 2)):
    """Bare text of plain samples; None if any is missing or empty (e.g. Opus p20 sample 1)."""
    by = {r["sample"]: r for r in plain_rows(model) if r["task"] == puzzle}
    out = [(by[s]["text"] or "").strip() if s in by else "" for s in samples]
    return out if all(out) else None


def listing(answers):
    return "\n".join("- " + a for a in answers)


def arm_text(arm, drafts=None, earlier=None):
    d = dict(d1=drafts[0], d2=drafts[1], d3=drafts[2]) if drafts else {}
    if arm == "plain":
        return None
    if arm == "keep":
        return KEEP
    if arm == "critic":
        return CRITIC
    if arm == "unusual":
        return UNUSUAL
    if arm == "beat":
        return BEAT.format(**d)
    if arm == "exclude":
        return EXCLUDE.format(**d)
    if arm == "critic_chain":
        return CRITIC_CHAIN.format(listing=listing(earlier)) if earlier else CRITIC
    if arm == "beat_chain":
        return BEAT_CHAIN.format(listing=listing(earlier), **d) if earlier else BEAT.format(**d)
    raise ValueError(arm)


def prompt_for(brief, arm, drafts=None, earlier=None):
    extra = arm_text(arm, drafts, earlier)
    return brief if extra is None else brief + "\n\n" + extra


def call_id(puzzle, model, arm, sample):
    return f"pc-{puzzle}-{model}-{arm}-{sample}"


# ---------------------------------------------------------------- calling

def call_claude(model, prompt, budget, timeout=1800):
    """One `claude -p` call, as the earlier project's ClaudeCliClient makes it, plus --max-budget-usd."""
    cmd = ["claude", "-p", prompt, "--model", MODELS[model], "--system-prompt", MINIMAL_SYSTEM, "--tools", "",
           "--safe-mode", "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence",
           "--output-format", "json"]
    if budget:
        cmd += ["--max-budget-usd", str(budget)]
    env = {k: v for k, v in os.environ.items() if k != "ANTHROPIC_API_KEY"}
    t0 = time.time()
    with tempfile.TemporaryDirectory() as cwd:
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=cwd, timeout=timeout)
            try:
                reply = json.loads(p.stdout)
            except json.JSONDecodeError:
                reply = dict(is_error=True, result=None, stdout=p.stdout[-2000:])
            reply["returncode"] = p.returncode
            if p.stderr:
                reply["stderr"] = p.stderr[-2000:]
        except subprocess.TimeoutExpired:
            reply = dict(is_error=True, result=None, stderr=f"timed out after {timeout}s")
    reply["wall_seconds"] = round(time.time() - t0, 1)
    return reply


def quota_hit(reply):
    """The subscription limit, not a model result: not recorded, so a rerun retries the call."""
    low = (json.dumps(reply.get("result")) + str(reply.get("stderr", "")) + str(reply.get("stdout", ""))).lower()
    return reply.get("is_error") and any(s in low for s in ("usage limit", "rate limit", "limit reached"))


def load(name):
    path = os.path.join(RESULTS, f"{name}.jsonl")
    if not os.path.exists(path):
        return {}
    with open(path) as f:
        rows = [json.loads(line) for line in f if line.strip()]
    return {r["id"]: r for r in rows}


def plan(puzzles, models, arms, samples):
    """Calls in run order: non-chain arms first, then chain arms one sample index at a time."""
    calls = []
    plain_arms = [a for a in arms if a not in CHAIN_ARMS]
    chain_arms = [a for a in arms if a in CHAIN_ARMS]
    for p in puzzles:
        for m in models:
            for a in plain_arms:
                for s in samples:
                    calls.append(dict(id=call_id(p, m, a, s), puzzle=p, model=m, arm=a, sample=s))
    for s in samples:
        for p in puzzles:
            for m in models:
                for a in chain_arms:
                    calls.append(dict(id=call_id(p, m, a, s), puzzle=p, model=m, arm=a, sample=s))
    return calls


def earlier_answers(done, c):
    """Extracted answers of this file's samples 0..k-1 for the same puzzle, model and arm (None if any missing)."""
    out = []
    for j in range(c["sample"]):
        r = done.get(call_id(c["puzzle"], c["model"], c["arm"], j))
        if r is None:
            return None
        text = (r["reply"].get("result") or "").strip()
        got = P.check(c["puzzle"], text)
        out.append(got.get("answer") or text or "(no answer)")
    return out


def build(c, done, draft_samples, br):
    ds = DRAFT_OVERRIDE.get((c["puzzle"], c["model"]), draft_samples)
    drafts = drafts_for(c["puzzle"], c["model"], ds) if c["arm"] in DRAFT_ARMS else None
    if c["arm"] in DRAFT_ARMS and drafts is None:
        return None, None, "a draft is missing or empty"
    earlier = None
    if c["arm"] in CHAIN_ARMS and c["sample"] > 0:
        earlier = earlier_answers(done, c)
        if earlier is None:
            return None, None, "an earlier chain sample is missing"
    return prompt_for(br[c["puzzle"]], c["arm"], drafts, earlier), drafts, None


def run(name, puzzles, models, arms, samples, max_cost, budget, draft_samples, dry):
    if os.environ.get("ANTHROPIC_API_KEY") and not dry:
        print("note: ANTHROPIC_API_KEY is set in this shell; it is removed from every call's environment.")
    out_path = os.path.join(RESULTS, f"{name}.jsonl")
    done = load(name)
    spent = sum(r.get("cost") or 0 for r in done.values())
    br = briefs()
    todo = [c for c in plan(puzzles, models, arms, samples) if c["id"] not in done]
    print(f"{len(todo)} calls to make, {len(done)} already in {out_path}, ${spent:.4f} spent so far")
    for c in todo:
        if max_cost is not None and spent >= max_cost:
            print(f"stopped: ${spent:.4f} reached the cap of ${max_cost}. Rerun to continue.")
            return 2
        prompt, drafts, why = build(c, done, draft_samples, br)
        if prompt is None:
            print(f"skipped {c['id']}: {why}")
            continue
        if dry:
            print(f"--- {c['id']}\n{prompt}\n")
            continue
        reply = call_claude(c["model"], prompt, budget)
        if quota_hit(reply):
            print(f"stopped at {c['id']}: subscription limit. Rerun later to continue.\n{reply}")
            return 2
        cost = reply.get("total_cost_usd") or 0
        spent += cost
        row = dict(c, prompt=prompt, drafts=drafts, system=MINIMAL_SYSTEM, call_budget=budget, reply=reply, cost=cost)
        with open(out_path, "a") as f:
            f.write(json.dumps(row) + "\n")
        done[c["id"]] = row
        u = reply.get("usage") or {}
        print(f"{c['id']}: ${cost:.4f} out {u.get('output_tokens')} {reply.get('wall_seconds')}s "
              f"{'ERROR ' if reply.get('is_error') else ''}{reply.get('stop_reason')} -> "
              f"{(reply.get('result') or '').strip()[:80]!r}  [total ${spent:.4f}]", flush=True)
    return 0


# ---------------------------------------------------------------- scoring

def canon(puzzle, family):
    """Order-free form: the checker's family for points puzzles is the points in the order given."""
    if family is None:
        return None
    if P.specs()[puzzle]["kind"] == "points":
        return tuple(sorted(tuple(map(int, xy.strip("()").split(","))) for xy in family.split()))
    return family


def score(name):
    rows = list(load(name).values())
    out = []
    for m in sorted({r["model"] for r in rows}):
        pool = [dict(task=r["task"], mechanism="baseline", sample=r["sample"], text=r["text"]) for r in plain_rows(m)]
        mine = [dict(task=r["puzzle"], mechanism=r["arm"], sample=r["sample"], id=r["id"],
                     text=(r["reply"].get("result") or ""), _row=r) for r in rows if r["model"] == m]
        mine_tasks = {r["task"] for r in mine}
        pool = [r for r in pool if r["task"] in mine_tasks]
        both = pool + mine
        for r in both:
            r.update(P.check(r["task"], r["text"]))
            r.setdefault("family", None)
        default = P.add_flags(both)  # default = most common valid plain answer per puzzle in this input
        for r in mine:
            src = r.pop("_row")
            d = default[r["task"]]
            drafts = {canon(r["task"], P.check(r["task"], t).get("family")) for t in (src.get("drafts") or [])}
            u = src["reply"].get("usage") or {}
            out.append(dict(
                id=r["id"], puzzle=r["task"], model=m, arm=r["mechanism"], sample=r["sample"],
                valid=r["valid"], detail=r["detail"], answer=r["answer"], nondefault=r["nondefault"],
                beyond=r["beyond"], default=d,
                nondefault_set=bool(r["valid"] and canon(r["task"], r["family"]) != canon(r["task"], d)),
                in_drafts=(canon(r["task"], r["family"]) in drafts) if src.get("drafts") and r["valid"] else None,
                cost=src.get("cost"), output_tokens=u.get("output_tokens"),
                thinking_tokens=(u.get("output_tokens_details") or {}).get("thinking_tokens"),
                seconds=src["reply"].get("wall_seconds"), is_error=src["reply"].get("is_error"),
                stop_reason=src["reply"].get("stop_reason"), subtype=src["reply"].get("subtype")))
    path = os.path.join(RESULTS, f"{name}.scored.jsonl")
    with open(path, "w") as f:
        f.write("".join(json.dumps(r) + "\n" for r in out))
    print("| puzzle | model | arm | s | answer | valid | non-default | non-default (as a set) | in drafts | beyond known | $ | out tok | s |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    yn = {True: "yes", False: "no", None: "-"}
    for r in sorted(out, key=lambda r: (r["puzzle"], r["model"], ARMS.index(r["arm"]), r["sample"])):
        print(f"| {r['puzzle']} | {r['model']} | {r['arm']} | {r['sample']} | {r['answer']} | {yn[r['valid']]}"
              f"{'' if r['valid'] else ' (' + r['detail'] + ')'} | {yn[r['nondefault']]} | {yn[r['nondefault_set']]} | "
              f"{yn[r['in_drafts']]} | {yn[r['beyond']]} | {r['cost']:.4f} | {r['output_tokens']} | {r['seconds']} |")
    print(f"\ntotal ${sum(r['cost'] or 0 for r in out):.4f} over {len(out)} calls; wrote {path}")
    return 0


# ---------------------------------------------------------------- checks

def test():
    import openlist
    assert BEAT == openlist.BEAT and EXCLUDE == openlist.EXCLUDE, "BEAT/EXCLUDE differ from lab/openlist.py"
    br = briefs()
    assert br["p10"] == ("Give an English word that contains each of the five vowels a, e, i, o and u exactly "
                         "once, in that alphabetical order.\n\nReply with only the word. No explanation.")
    d = drafts_for("p10", "sonnet")
    assert d == ["facetious", "abstemious", "abstemious"], d
    assert drafts_for("p20", "opus") is None  # Opus p20 sample 1 is empty
    p = prompt_for(br["p10"], "beat", d)
    assert p.startswith(br["p10"] + "\n\nOther attempts") and "Attempt 3:\nabstemious\n\nGive" in p
    assert prompt_for(br["p10"], "critic").endswith("\n\n" + CRITIC)
    assert "- facetious\n- abstemious" in prompt_for(br["p10"], "critic_chain", earlier=["facetious", "abstemious"])
    assert canon("p18", "(0,0) (6,0)") == canon("p18", "(6,0) (0,0)")
    assert len(plan(["p10", "p18"], ["sonnet", "opus"], ["beat", "exclude", "keep", "critic"], [0])) == 16
    print("ok")
    return 0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("test")
    r = sub.add_parser("run")
    r.add_argument("name")
    r.add_argument("--puzzles", default=",".join(PUZZLES))
    r.add_argument("--models", default="sonnet,opus")
    r.add_argument("--arms", default="beat,exclude,keep,critic")
    r.add_argument("--samples", default="0", help="comma-separated sample indices, or n5 for 0..4")
    r.add_argument("--draft-samples", default="0,1,2")
    r.add_argument("--max-cost", type=float, required=True, help="stop starting calls once the file's total reaches this")
    r.add_argument("--call-budget", type=float, default=0.5, help="passed to claude -p --max-budget-usd")
    r.add_argument("--dry-run", action="store_true")
    s = sub.add_parser("score")
    s.add_argument("name")
    a = ap.parse_args()
    if a.cmd == "test":
        return test()
    if a.cmd == "score":
        return score(a.name)
    samples = list(range(int(a.samples[1:]))) if a.samples.startswith("n") else [int(x) for x in a.samples.split(",")]
    arms = a.arms.split(",")
    assert all(x in ARMS for x in arms), arms
    return run(a.name, a.puzzles.split(","), a.models.split(","), arms, samples, a.max_cost, a.call_budget,
               tuple(int(x) for x in a.draft_samples.split(",")), a.dry_run)


if __name__ == "__main__":
    sys.exit(main())
