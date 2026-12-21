"""Paired change of a mechanism against the exact answer it started from.

    uv run python -m engine.paired data/runs/round3.scored.jsonl \
        flaw_inversion_repair:flaw_inversion constraint_repair:distant_transfer

Each pair is child:parent. A child arm that reuses its parent's answer for the
same task and sample number can be compared answer by answer, which removes the
variation between drafts from the estimate.
"""
from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from .models import embed
from .run import load_rows

FIELDS = ("known_distance", "default_distance", "value", "surprisal")


def pairs(rows, child, parent):
    """{task: [(child row, parent row), ...]} matched on sample number."""
    idx = {(r["task"], r["sample"]): r for r in rows if r["mechanism"] == parent}
    out = defaultdict(list)
    for r in rows:
        if r["mechanism"] == child and (r["task"], r["sample"]) in idx:
            out[r["task"]].append((r, idx[(r["task"], r["sample"])]))
    return out


def paired_diff(by_task: dict, n_boot: int = 2000, seed: int = 0):
    """Mean over tasks of the mean within-pair difference, with a 95% bootstrap
    interval that resamples tasks and then pairs within each task."""
    tasks = sorted(by_task)
    point = float(np.mean([by_task[t].mean() for t in tasks]))
    rng = np.random.default_rng(seed)
    boots = []
    for _ in range(n_boot):
        picked = rng.choice(len(tasks), len(tasks))
        boots.append(np.mean([rng.choice(by_task[tasks[i]], len(by_task[tasks[i]])).mean() for i in picked]))
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return point, float(lo), float(hi)


def fmt(d) -> str:
    p, lo, hi = d
    return f"{p:+.3f} [{lo:+.3f}, {hi:+.3f}]{'*' if lo > 0 or hi < 0 else ''}"


def summarise(rows, child, parent, cut) -> dict:
    ps = pairs(rows, child, parent)
    flat = [p for v in ps.values() for p in v]
    out = {"n": len(flat)}
    for field in FIELDS:
        d = {t: np.array([c[field] - p[field] for c, p in v if field in c and field in p]) for t, v in ps.items()}
        d = {t: v for t, v in d.items() if len(v)}
        if d:
            out[field] = paired_diff(d)
    out["gate"] = (np.mean([p["gate"] for _, p in flat]), np.mean([c["gate"] for c, _ in flat]))
    good = lambda r: r["known_distance"] > cut[r["task"]] and r["gate"] and r["value"] >= 4
    out["good"] = (np.mean([good(p) for _, p in flat]), np.mean([good(c) for c, _ in flat]))
    # how far the rewrite moved the text, and how often it left it as it was
    a, b = embed([c["text"] for c, _ in flat]), embed([p["text"] for _, p in flat])
    moved = 1 - (a * b).sum(axis=1)
    out["moved"] = float(np.mean(moved))
    out["unchanged"] = float(np.mean([c["text"].strip() == p["text"].strip() for c, p in flat]))
    # pairs where an unusual parent became an ordinary child, and the reverse
    far = lambda r: r["known_distance"] > cut[r["task"]]
    out["lost_far"] = float(np.mean([far(p) and not far(c) for c, p in flat]))
    out["gained_far"] = float(np.mean([far(c) and not far(p) for c, p in flat]))
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("scored")
    ap.add_argument("pairs", nargs="+", help="child:parent")
    args = ap.parse_args(argv)
    rows = load_rows(Path(args.scored))
    plain = defaultdict(list)
    for r in rows:
        if r["mechanism"] == "baseline":
            plain[r["task"]].append(r["known_distance"])
    cut = {t: float(np.percentile(v, 90)) for t, v in plain.items()}
    for spec in args.pairs:
        child, parent = spec.split(":")
        s = summarise(rows, child, parent, cut)
        print(f"\n{child} against its {parent} drafts ({s['n']} pairs)")
        for field in FIELDS:
            if field in s:
                print(f"  {field:17s} {fmt(s[field])}")
        print(f"  gate pass         {100 * s['gate'][0]:.0f}% to {100 * s['gate'][1]:.0f}%")
        print(f"  novel and good    {100 * s['good'][0]:.0f}% to {100 * s['good'][1]:.0f}%")
        print(f"  text moved        {s['moved']:.3f} mean distance; {100 * s['unchanged']:.0f}% left word for word")
        print(f"  beyond the cut    lost by {100 * s['lost_far']:.0f}% of pairs, gained by {100 * s['gained_far']:.0f}%")
    return 0


if __name__ == "__main__":
    sys.exit(main())
