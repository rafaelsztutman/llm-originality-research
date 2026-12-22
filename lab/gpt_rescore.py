"""The OpenAI replication of the third study, scored again from its records (gpt-plan.md). No model call is made
and no record is written. The runner (lab/gpt_study3.py) scores each part once and then refuses to score it again;
this script is the read-only check on it, and it adds the graded measures for the follow-up arms.

  python3 -B lab/gpt_rescore.py            # the pilots, the batch, the follow-up and the three tests

Its printed output is kept in results/gpt-6.2-astra-rescore.txt.

The checkers are those of lab/families.py and the scoring functions those of lab/study3.py. A reply is original
if, in some case, it has a right answer strictly better than every right answer of the 8 plain batch replies of
its task (for a plain reply, the other 7). Tokens are output tokens with reasoning counted, and a beat the drafts
reply also carries the tokens of its three draft calls.
"""
import json
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import families as F  # noqa: E402
import study3 as S  # noqa: E402
from study3extra import kind  # noqa: E402
from study3follow import exact_interval  # noqa: E402

RESULTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results")
MODEL = "gpt-6.2-astra"
TASKS = ("queens", "no3line", "addchain", "spread", "heilbronn", "snake", "divchain")
ARMS = (("plain", "batch", "plain", "low", 8), ("medium", "batch", "plain_high", "medium", 4),
        ("beat", "batch", "beat", "low", 4), ("high", "follow", "plain_high", "high", 4),
        ("xhigh", "follow", "plain_xhigh", "xhigh", 4))
PILOT_LIMIT = 50000   # output tokens a reply, the pilot's keep rule in gpt-plan.md


def read(name):
    with open(os.path.join(RESULTS, name)) as f:
        return [json.loads(line) for line in f]


def values(r):
    if not S.usable(r):
        return {c: None for c in F.TASKS[r["task"]]["cases"]}
    return F.judge_reply(r["task"], r["reply"]["result"])[0]


def tokens(r):
    return r["reply"]["usage"]["output_tokens"]


def pilot(name):
    """The keep rule of study3-plan.md on 3 plain replies a task: every reply usable and within the limit, some
    reply right in at least 2 of the 3 cases, and at least 2 cases where the best right value is short of the best
    known."""
    rows, kept = read(name), []
    for t, task in F.TASKS.items():
        rs = [r for r in rows if r["task"] == t]
        vs = [values(r) for r in rs]
        ok = all(S.usable(r) and tokens(r) <= PILOT_LIMIT for r in rs)
        right = max(sum(v[c] is not None for c in task["cases"]) for v in vs)
        room = 0
        for c in task["cases"]:
            got = [task["sense"] * v[c] for v in vs if v[c] is not None]
            room += bool(got) and task["sense"] * task["best"][c] - max(got) > F.EPS
        if ok and right >= 2 and room >= 2:
            kept.append(t)
    print(f"{name}: {len(rows)} plain replies, {sum(map(tokens, rows))} output tokens, kept {len(kept)}: "
          + " ".join(kept))
    return kept


def main():
    pilot("gpt-pilot.jsonl")
    kept = pilot(f"{MODEL}-pilot.jsonl")
    assert tuple(kept) == TASKS
    rows = {"batch": read(f"{MODEL}-batch.jsonl"), "follow": read(f"{MODEL}-follow.jsonl")}
    by_id = {r["id"]: r for part in rows.values() for r in part}
    for part, rs in rows.items():
        events = {e for r in rs for e in r["reply"]["events"]}
        print(f"{part}: {len(rs)} calls, {sum(not S.usable(r) for r in rs)} failed or refused, "
              f"{sum(r['attempt'] > 1 for r in rs)} repeated, {sum(map(tokens, rs))} output tokens, "
              f"{sum(r['reply']['wall_seconds'] for r in rs):.0f} seconds, events {sorted(events)}")
    share, total = {a: [] for a, *_ in ARMS}, {}
    print(f"\n  {'task':10s}" + "".join(f"{a:>8s}" for a, *_ in ARMS))
    cells = {}
    for t in TASKS:
        plain = [values(r) for r in rows["batch"] if r["task"] == t and r["arm"] == "plain"]
        for a, part, arm, effort, n in ARMS:
            rs = [r for r in rows[part] if r["task"] == t and r["arm"] == arm]
            assert len(rs) == n and all(r["effort"] == effort and r["model"] == MODEL for r in rs)
            out = []
            for i, r in enumerate(rs):
                pool = plain[:i] + plain[i + 1:] if a == "plain" else plain
                v = values(r)
                out.append(dict(original=S.original(t, v, pool), gap=S.gap_closed(t, v, pool),
                                kind=kind(t, v, pool), wrong=sum(x is None for x in v.values()),
                                own=tokens(r), drafts=sum(tokens(by_id[p]) for p in r["prior_ids"]),
                                reasoning=r["reply"]["usage"]["reasoning_output_tokens"]))
            cells[t, a] = out
            share[a].append(sum(o["original"] for o in out) / n)
        print(f"  {t:10s}" + "".join(f"{sum(o['original'] for o in cells[t, a]):>3d} of {n}" for a, _, _, _, n in ARMS))
    print(f"\n  {'arm':8s}{'effort':8s}{'original':>10s}{'gap':>7s}{'best':>6s}{'above':>7s}{'wrong':>7s}"
          f"{'tokens':>8s}{'own':>8s}{'reasoning':>11s}")
    for a, _, _, effort, n in ARMS:
        out = [o for t in TASKS for o in cells[t, a]]
        gaps = [sum(o["gap"] for o in cells[t, a]) / n for t in TASKS]
        total[a] = sum(o["own"] + o["drafts"] for o in out) / len(out)
        print(f"  {a:8s}{effort:8s}{sum(o['original'] for o in out):>4d} of {len(out):<3d}{sum(gaps) / len(gaps):>7.3f}"
              f"{sum(o['kind'] == 'best' for o in out):>6d}{sum(o['kind'] == 'above' for o in out):>7d}"
              f"{sum(o['wrong'] for o in out):>7d}{total[a]:>8.0f}{sum(o['own'] for o in out) / len(out):>8.0f}"
              f"{sum(o['reasoning'] for o in out) / len(out):>11.0f}")
    print("  gap: share of the gap between the best plain answer and the best known value closed, mean over tasks.")
    print("  best: original replies that reach the best known value. tokens: with the three draft calls counted.")
    print()
    for name, b, note in (("G1", "plain", "the planned test"), ("G2", "medium", "secondary"),
                          ("G3", "high", "secondary, chosen after the batch was scored")):
        d = [x - y for x, y in zip(share["beat"], share[b])]
        lo, hi = exact_interval(d)
        print(f"  {name} beat minus {b} ({note}): mean {sum(d) / len(d):+.3f}, exact two-sided sign-flip p "
              f"{S.signflip(d):.4f}, 95% interval {lo:+.2f} to {hi:+.2f}, tokens {total['beat'] / total[b]:.2f} "
              f"times the other arm's")
    # Read after the fact: the best of three medium replies, for each way of leaving one of a task's four out.
    best3 = [[any(o["original"] for j, o in enumerate(cells[t, "medium"]) if j != i) for i in range(4)] for t in TASKS]
    d = [x - sum(b) / 4 for x, b in zip(share["beat"], best3)]
    print(f"  Read after the fact: the best of three medium replies is original in {sum(map(sum, best3))} of 28 triples "
          f"(the triples share replies), at {3 * total['medium']:.0f} tokens; beat minus it: mean {sum(d) / len(d):+.3f}, "
          f"exact two-sided sign-flip p {S.signflip(d):.4f}")


if __name__ == "__main__":
    main()
