"""Decision 13 run 1 summary: this lab's arms, the earlier project's plain answers and its chained
critic_one_prompt2, scored together by the earlier project's checkers (read-only import).

Run with a Python that has the earlier project's dependencies (see lab/puzzlecross.py):
  first-study/.venv/bin/python -B lab/crossscore.py batch20a

Per model and arm, over the 11 puzzles:
- valid: share of answers the checker accepts;
- non-default: share of answers (where the puzzle has a default) that are valid and not the most common
  valid plain answer, compared as a set for points puzzles (order-free);
- beyond known: share of answers (p10, p11, p17, p20 only) valid and off the puzzle's known list;
- per five: distinct valid answers among samples 0 to 4, averaged over retrieval puzzles (p10, p11, p19,
  p20) and placement puzzles (p16 to p18).
"""
import sys

sys.dont_write_bytecode = True

import json  # noqa: E402
import os  # noqa: E402
from collections import defaultdict  # noqa: E402
from math import comb  # noqa: E402

LAB = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, LAB)
import puzzlecross as X  # noqa: E402

P = X.P
RUNS = os.path.join(X.EARLIER, "data/runs")
THEIR_CRITIC = {m: [os.path.join(RUNS, f"puzzles_{m}_one2{s}.jsonl") for s in ("", ".w2", ".w3")]
                for m in ("sonnet", "opus")}
RETRIEVAL = ("p10", "p11", "p19", "p20")
PLACEMENT = ("p16", "p17", "p18")
ORDER = ["plain", "their critic (chained, steps written)", "keep", "beat", "exclude", "critic",
         "critic_chain", "beat_chain"]


def their_critic(model):
    rows = []
    for path in THEIR_CRITIC[model]:
        for line in open(path):
            if line.strip():
                r = json.loads(line)
                rows.append(dict(task=r["task"], mechanism="their critic (chained, steps written)",
                                 sample=int(r["sample"]), text=r["text"] or ""))
    return rows


def fisher_greater(a, n, b, m):
    """One-sided p that the first rate (a of n) exceeds the second (b of m)."""
    k, tot = a + b, n + m
    return sum(comb(n, i) * comb(m, k - i) for i in range(a, min(n, k) + 1)) / comb(tot, k)


def collect(name):
    mine = list(X.load(name).values())
    out = []
    for m in ("sonnet", "opus"):
        pool = [dict(task=r["task"], mechanism="baseline", sample=int(r["sample"]), text=r["text"] or "")
                for r in X.plain_rows(m)]
        rows = [dict(task=r["puzzle"], mechanism=r["arm"], sample=r["sample"],
                     text=(r["reply"].get("result") or ""), error=r["reply"].get("is_error"),
                     cost=r.get("cost") or 0) for r in mine if r["model"] == m]
        tasks = set(X.PUZZLES)
        pool = [r for r in pool if r["task"] in tasks]
        both = pool + their_critic(m) + rows
        for r in both:
            r.update(P.check(r["task"], r["text"]))
            r.setdefault("family", None)
        default = P.add_flags([r for r in both])
        for r in both:
            r["model"] = m
            d = default.get(r["task"])
            spec = P.specs()[r["task"]]
            if r["nondefault"] is None or "best" in spec or spec["kind"] != "points":
                r["nd_set"] = r["nondefault"]
            else:  # points: compare as a set, not in the order given
                r["nd_set"] = bool(r["valid"] and X.canon(r["task"], r["family"]) != X.canon(r["task"], d))
            if r["mechanism"] == "baseline":
                r["mechanism"] = "plain"
            r["key"] = X.canon(r["task"], r["family"]) if r["family"] is not None else (r.get("answer") or "")
            out.append(r)
    return out


def summary(rows):
    by = defaultdict(list)
    for r in rows:
        by[(r["model"], r["mechanism"])].append(r)
    print("| Model | Arm | Answers | Valid | Non-default (as a set) | Beyond known | Per five, retrieval | Per five, placement | Cost |")
    print("|---|---|---|---|---|---|---|---|---|")
    stats = {}
    for m in ("sonnet", "opus"):
        for arm in ORDER:
            rs = by.get((m, arm))
            if not rs:
                continue
            v = sum(1 for r in rs if r["valid"])
            nd = [r for r in rs if r["nd_set"] is not None]
            ndy = sum(1 for r in nd if r["nd_set"])
            bk = [r for r in rs if r["beyond"] is not None]
            bky = sum(1 for r in bk if r["beyond"])

            def per5(tasks):
                vals = []
                for t in tasks:
                    five = [r for r in rs if r["task"] == t and r["sample"] < 5]
                    if len(five) == 5:
                        vals.append(len({r["key"] for r in five if r["valid"]}))
                return sum(vals) / len(vals) if vals else None
            pr, pp = per5(RETRIEVAL), per5(PLACEMENT)
            cost = sum(r.get("cost") or 0 for r in rs)
            stats[(m, arm)] = (ndy, len(nd), bky, len(bk))
            f = (lambda x: "-" if x is None else f"{x:.1f}")
            print(f"| {m} | {arm} | {len(rs)} | {v}/{len(rs)} ({100*v/len(rs):.0f}%) | {ndy}/{len(nd)} "
                  f"({100*ndy/max(1,len(nd)):.0f}%) | {bky}/{len(bk)} ({100*bky/max(1,len(bk)):.0f}%) | "
                  f"{f(pr)} | {f(pp)} | {'-' if arm in ORDER[:2] else f'${cost:.2f}'} |")
    print("\nOne-sided Fisher tests, arm above plain (non-default; beyond known):")
    for (m, arm), (a, n, b, k) in stats.items():
        if arm == "plain":
            continue
        pa, pn, pb, pk = stats[(m, "plain")]
        print(f"- {m} {arm}: non-default p = {fisher_greater(a, n, pa, pn):.4f}; beyond p = {fisher_greater(b, k, pb, pk):.4f}")
    tc = {m: stats.get((m, "their critic (chained, steps written)")) for m in ("sonnet", "opus")}
    print("\nAgainst their chained critic (two-sided view: p that the arm is above it, and below it):")
    for (m, arm), (a, n, b, k) in stats.items():
        if arm in ORDER[:2] or not tc[m]:
            continue
        ta, tn, tb, tk = tc[m]
        print(f"- {m} {arm}: beyond above p = {fisher_greater(b, k, tb, tk):.3f}, below p = {fisher_greater(tb, tk, b, k):.3f}")


def by_puzzle(rows, arms=("keep", "beat", "exclude", "critic", "critic_chain", "beat_chain")):
    print("\nValid / beyond known (or non-default) per puzzle, 5 answers each:")
    for m in ("sonnet", "opus"):
        for t in X.PUZZLES:
            cells = []
            for arm in ("plain",) + tuple(arms) + ("their critic (chained, steps written)",):
                rs = [r for r in rows if r["model"] == m and r["task"] == t and r["mechanism"] == arm and r["sample"] < 5]
                if not rs:
                    cells.append("-")
                    continue
                v = sum(1 for r in rs if r["valid"])
                b = [r for r in rs if r["beyond"] is not None]
                n = [r for r in rs if r["nd_set"] is not None]
                extra = (f"b{sum(1 for r in b if r['beyond'])}" if b else
                         f"n{sum(1 for r in n if r['nd_set'])}" if n else "")
                cells.append(f"{v}{extra}")
            print(f"{m} {t}: " + " | ".join(cells))


def main():
    name = sys.argv[1]
    rows = collect(name)
    summary(rows)
    by_puzzle(rows)
    errs = [r for r in rows if r.get("error")]
    print(f"\nerrors: {len(errs)}")


if __name__ == "__main__":
    main()
