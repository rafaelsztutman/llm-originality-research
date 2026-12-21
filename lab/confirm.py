"""The confirming batch: two new worlds, drafts nobody picked, the analysis fixed in confirm-plan.md.

Per world and model: 24 plain replies, then 20 replies for each of four arms. The beat-the-drafts arm is shown
three plain replies from this same batch, in turn, as they came. Tools are off, as in lab/run.py.

  python3 -B lab/confirm.py dry                          # the calls and one prompt per arm, no model calls
  python3 -B lab/confirm.py run permutations --model sonnet --max-cost 5 [--workers 4]
  python3 -B lab/confirm.py run permutations --model opus --max-cost 25     # the cap counts all spending so far
  python3 -B lab/confirm.py score
  python3 -B lab/confirm.py test                         # the statistics against known values, no model calls
"""
import argparse
import json
import math
import os
import sys
import threading
from concurrent.futures import ThreadPoolExecutor

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run as R  # noqa: E402
from claims import extract_claims  # noqa: E402
from openlist import BEAT  # noqa: E402  (the skill's general level 3 text, word for word)
from prompts import SYSTEM, build_prompt  # noqa: E402
from score import envelope, judge, tighter_at  # noqa: E402
from worlds import WORLDS  # noqa: E402

K = R.K
CONFIRM_WORLDS = ("permutations", "graphs")
MODELS = ("sonnet", "opus")
N_PLAIN, N_ARM = 24, 20
ARMS = [  # condition, mechanism text key, effort flag
    ("unusual", "unusual", None),
    ("plain_high", "plain", "high"),
    ("keep_long_shot", "keep_long_shot", None),
    ("beat_drafts", None, None),
]
PATH = os.path.join(R.RESULTS, "confirm.jsonl")
FLOOR = {"opus": 1.0, "sonnet": 0.25}   # a call is priced at no less than this when the cap is checked


def spec(world):
    calls = []
    for model in MODELS:
        for s in range(N_PLAIN):
            calls.append(dict(id=f"cf-{world}-{model}-plain-{s}", world=world, model=model, condition="plain",
                              mechanism="plain", effort=None, sample=s))
        for cond, mech, effort in ARMS:
            for s in range(N_ARM):
                calls.append(dict(id=f"cf-{world}-{model}-{cond}-{s}", world=world, model=model, condition=cond,
                                  mechanism=mech, effort=effort, sample=s))
    return calls


def load():
    if not os.path.exists(PATH):
        return {}
    out = {}
    for line in open(PATH):
        r = json.loads(line)
        if usable(r) or r["id"] not in out:
            out[r["id"]] = r
    return out


def usable(r):
    rep = r.get("reply") or {}
    return isinstance(rep.get("result"), str) and not rep.get("is_error")


def draft_block(r):
    claims = extract_claims(r["reply"]["result"], K)
    return "\n".join("CLAIM: " + t for t in claims)


def drafts_for(c, plain):
    """Plain replies s, s+1, s+2 (round after 24) of the same world and model, as they came. A plain reply
    with no CLAIM line cannot be shown, so the next one takes its place."""
    picked, i = [], c["sample"]
    while len(picked) < 3 and i < c["sample"] + N_PLAIN:
        r = plain.get((c["world"], c["model"], i % N_PLAIN))
        if r is not None and usable(r) and draft_block(r):
            picked.append(r)
        i += 1
    return picked


def prompt_for(c, w, plain):
    target, op = R.TASKS[c["world"]]
    if c["condition"] != "beat_drafts":
        return build_prompt(w, target, op, K, c["mechanism"]), []
    d = drafts_for(c, plain)
    if len(d) < 3:
        return None, []
    text = BEAT.format(d1=draft_block(d[0]), d2=draft_block(d[1]), d3=draft_block(d[2]))
    return build_prompt(w, target, op, K, None, text=text), [r["id"] for r in d]


def plain_index(done):
    return {(r["world"], r["model"], r["sample"]): r for r in done.values() if r["condition"] == "plain"}


def run(world, max_cost, workers, models=MODELS):
    if os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY is set. This project only uses the subscription. Unset it and rerun.")
    w = WORLDS[world]()
    done = load()
    state = dict(spent=sum((r["reply"].get("total_cost_usd") or 0) for r in done.values()), dearest={})
    flying, lock = [], threading.Lock()
    print(f"spent so far ${state['spent']:.2f}, cap ${max_cost}")

    def one(c, plain):
        prompt, prior = prompt_for(c, w, plain)
        if prompt is None:
            return None
        with lock:
            price = lambda m: max(state["dearest"].get(m, 0.0), FLOOR[m])
            if state["spent"] + sum(price(m) for m in flying + [c["model"]]) >= max_cost:
                return None
            flying.append(c["model"])
        try:
            reply = R.call_claude(c["model"], prompt, c["effort"])
        finally:
            with lock:
                flying.remove(c["model"])
        rec = dict(c, prompt=prompt, prior_ids=prior, reply=reply, system=SYSTEM)
        cost = reply.get("total_cost_usd") or 0
        with lock:
            state["spent"] += cost
            state["dearest"][c["model"]] = max(state["dearest"].get(c["model"], 0.0), cost)
            with open(PATH, "a") as f:
                f.write(json.dumps(rec) + "\n")
        return rec

    for stage in ("plain", "arms"):
        done = load()
        plain = plain_index(done)
        todo = [c for c in spec(world) if (c["condition"] == "plain") == (stage == "plain")
                and c["model"] in models and not (c["id"] in done and usable(done[c["id"]]))]
        # one more run for a call that failed; a refusal is not run again (confirm-plan.md)
        todo = [c for c in todo if not (c["id"] in done and refused(done[c["id"]]))]
        if stage == "arms" and any(not usable(plain.get((world, m, s), {})) and not refused(plain.get((world, m, s), {}))
                                   for m in models for s in range(N_PLAIN)):
            print("the plain replies are not complete; run again before the other arms start")
            break
        with ThreadPoolExecutor(workers) as ex:
            recs = list(ex.map(lambda c: one(c, plain), todo))
        ran = [r for r in recs if r]
        print(f"{world} {stage}: {len(ran)} of {len(todo)} calls run, {sum(usable(r) for r in ran)} usable, "
              f"spent ${state['spent']:.2f}")
        if len(ran) < len(todo):
            print("some calls were not started (cost cap); run again to pick them up")
            break


def refused(r):
    rep = r.get("reply") or {}
    text = json.dumps(rep)[:4000].lower()
    return bool(rep) and not usable(r) and ("refus" in text or "usage policy" in text or "safety" in text)


# ---------------------------------------------------------------- the statistics of confirm-plan.md

def fisher(a, n1, b, n2):
    """Two-sided Fisher's exact test for a of n1 against b of n2: the sum of the tables no likelier than this one."""
    k, n = a + b, n1 + n2
    p = lambda x: math.comb(n1, x) * math.comb(n2, k - x) / math.comb(n, k)
    obs = p(a)
    return min(1.0, sum(p(x) for x in range(max(0, k - n2), min(k, n1) + 1) if p(x) <= obs * (1 + 1e-9)))


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    out, top = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        top = max(top, min(1.0, (len(ps) - rank) * ps[i]))
        out[i] = top
    return out


def wilson(x, n, z=1.959964):
    if n == 0:
        return 0.0, 1.0
    p, d = x / n, 1 + z * z / n
    mid, half = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, mid - half), min(1.0, mid + half)


def diff_interval(a, n1, b, n2):
    """Newcombe's interval for the difference of two shares, a/n1 minus b/n2."""
    p1, p2 = a / n1, b / n2
    l1, u1 = wilson(a, n1)
    l2, u2 = wilson(b, n2)
    return (p1 - p2 - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2),
            p1 - p2 + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2))


def selftest():
    assert abs(fisher(3, 4, 1, 4) - 0.4857142857) < 1e-9       # the tea-tasting table
    assert abs(fisher(10, 10, 0, 10) - 2 / math.comb(20, 10)) < 1e-12
    assert fisher(5, 10, 5, 10) == 1.0
    assert holm([0.01, 0.04, 0.03, 0.005]) == [0.03, 0.06, 0.06, 0.02]
    lo, hi = wilson(0, 40)
    assert lo == 0.0 and abs(hi - 0.0876) < 5e-4, (lo, hi)
    lo, hi = diff_interval(56, 70, 48, 80)                       # Newcombe 1998, a worked example
    assert abs(lo - 0.0524) < 5e-4 and abs(hi - 0.3339) < 5e-4, (lo, hi)
    calls = [c for w in CONFIRM_WORLDS for c in spec(w)]
    assert len(calls) == 416 and len({c["id"] for c in calls}) == 416
    fake = {("permutations", "opus", s): dict(id=f"p{s}", reply=dict(result=f"CLAIM: lis <= n - {s}\n" if s != 23 else "no"))
            for s in range(N_PLAIN)}
    c = dict(world="permutations", model="opus", sample=22, condition="beat_drafts")
    assert [r["id"] for r in drafts_for(c, fake)] == ["p22", "p0", "p1"]   # reply 23 has no claim and is skipped
    print("statistics and draft rotation hold")


def score():
    done = load()
    rows = {}
    for world in CONFIRM_WORLDS:
        w = WORLDS[world]()
        target, op = R.TASKS[world]
        for model in MODELS:
            cell = [r for r in done.values() if r["world"] == world and r["model"] == model]
            judged = {}
            for r in cell:
                if not usable(r):
                    judged[r["id"]] = None
                    continue
                cl = []
                for t in extract_claims(r["reply"]["result"], K):
                    j, v = judge(t, w, target, op)
                    cl.append(v if j["status"] == "true" else None)
                judged[r["id"]] = cl + [None] * (K - len(cl))   # a missing claim is a wrong claim
            plain = [r for r in cell if r["condition"] == "plain"]

            def env_without(skip):
                vecs = [v for r in plain if r["id"] != skip and judged[r["id"]] for v in judged[r["id"]] if v]
                if not vecs:
                    return None, None
                e = envelope(vecs, op)
                return e, [math.floor(x + 1e-9) for x in e]

            full = env_without(None)
            for r in cell:
                t = rows.setdefault((r["condition"], model, world), dict(n=0, orig=0, fl=0, wrong=0, claims=0,
                                                                        tokens=[], cost=0.0, failed=0))
                t["n"] += 1
                t["cost"] += r["reply"].get("total_cost_usd") or 0
                cl = judged[r["id"]]
                if cl is None:
                    t["failed"] += 1
                    continue
                t["tokens"].append((r["reply"].get("usage") or {}).get("output_tokens") or 0)
                t["wrong"] += sum(1 for v in cl if v is None)
                t["claims"] += len(cl)
                e, fe = env_without(r["id"]) if r["condition"] == "plain" else full
                if e is None:
                    continue
                t["orig"] += any(v and tighter_at(v, e, op) for v in cl)
                t["fl"] += any(v and tighter_at([math.floor(x + 1e-9) for x in v], fe, op) for v in cl)
    if not rows:
        print("no replies yet")
        return
    conds = ["plain"] + [a[0] for a in ARMS]
    print("Original replies with rounding removed (in brackets: without removing it), wrong claims, median output tokens")
    for model in MODELS:
        for cond in conds:
            parts, pooled = [], dict(n=0, fl=0)
            for world in CONFIRM_WORLDS:
                t = rows.get((cond, model, world))
                if not t:
                    parts.append(f"{world}: -")
                    continue
                med = sorted(t["tokens"])[len(t["tokens"]) // 2] if t["tokens"] else 0
                parts.append(f"{world}: {t['fl']}/{t['n']} ({t['orig']}), wrong {t['wrong']}/{t['claims']}, "
                             f"{med} tok, ${t['cost']:.2f}, failed {t['failed']}")
                pooled["n"] += t["n"]
                pooled["fl"] += t["fl"]
            print(f"  {model:7s} {cond:15s} pooled {pooled['fl']}/{pooled['n']} | " + " | ".join(parts))

    def pooled(cond, model):
        ts = [rows[(cond, model, w)] for w in CONFIRM_WORLDS if (cond, model, w) in rows]
        return sum(t["fl"] for t in ts), sum(t["n"] for t in ts)

    tests = [("C1 keep going against plain, Opus", "keep_long_shot", "plain", "opus"),
             ("C2 beat the drafts against plain, Opus", "beat_drafts", "plain", "opus"),
             ("C3 beat the drafts against plain, Sonnet", "beat_drafts", "plain", "sonnet"),
             ("C4 keep going against plain at high effort, Opus", "keep_long_shot", "plain_high", "opus")]
    ps, lines = [], []
    for name, a, b, model in tests:
        (x, n1), (y, n2) = pooled(a, model), pooled(b, model)
        if not n1 or not n2:
            ps.append(1.0)
            lines.append(f"  {name}: not run yet")
            continue
        p = fisher(x, n1, y, n2)
        lo, hi = diff_interval(x, n1, y, n2)
        ps.append(p)
        lines.append(f"  {name}: {x}/{n1} against {y}/{n2}, difference {x / n1 - y / n2:+.0%} "
                     f"(95% interval {lo:+.0%} to {hi:+.0%}), p = {p:.4g}")
    print("Tests (Fisher's exact, two-sided, worlds pooled; Holm over the four):")
    for line, adj in zip(lines, holm(ps)):
        print(line + (f", corrected p = {adj:.4g}" if "not run" not in line else ""))


def dry():
    total = 0
    for world in CONFIRM_WORLDS:
        calls = spec(world)
        total += len(calls)
        print(f"{world}: {len(calls)} calls")
        w = WORLDS[world]()
        fake = {(world, m, s): dict(id=f"cf-{world}-{m}-plain-{s}", reply=dict(
            result=f"CLAIM: (plain reply {s}, claim 1)\nCLAIM: (plain reply {s}, claim 2)\nCLAIM: (plain reply {s}, claim 3)"))
            for m in MODELS for s in range(N_PLAIN)}
        for cond in ["plain"] + [a[0] for a in ARMS]:
            c = next(c for c in calls if c["condition"] == cond and c["model"] == "opus")
            print(f"\n--- {world}, {cond}" + (f", --effort {c['effort']}" if c["effort"] else "") + " ---")
            print(prompt_for(c, w, fake)[0])
    print(f"\n{total} calls in all")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("dry", "run", "score", "test"))
    ap.add_argument("world", nargs="?", choices=CONFIRM_WORLDS)
    ap.add_argument("--max-cost", type=float, default=0.0)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--model", choices=MODELS, default=None, help="run one model's calls only (a part of 104 calls)")
    a = ap.parse_args()
    if a.cmd == "dry":
        dry()
    elif a.cmd == "test":
        selftest()
    elif a.cmd == "score":
        score()
    else:
        run(a.world, a.max_cost, a.workers, (a.model,) if a.model else MODELS)


if __name__ == "__main__":
    main()
