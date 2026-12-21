"""Blind rating in the terminal. Mechanism and model are hidden and order is shuffled.

    uv run python -m engine.rate data/runs/round1.jsonl --n 30

Ratings are appended to <run>.ratings.jsonl; rerunning continues with unrated items.
Compare them with the judge using:  uv run python -m engine.rate <run> --compare

With --spread, half of the items are ones the judge scored 4 or lower. The judge
gives most answers the same high score, so a plain sample says little about
whether its low scores mean anything.
"""
from __future__ import annotations

import argparse
import itertools
import json
import random
import sys
from pathlib import Path

import numpy as np

from .run import load_rows
from .tasks import load_tasks

KEY = ("model", "task", "mechanism", "sample")


def ask(label: str) -> int | None:
    while True:
        a = input(f"  {label} (1-5, q to stop): ").strip().lower()
        if a == "q":
            return None
        if a in {"1", "2", "3", "4", "5"}:
            return int(a)


def deal(rows: list[dict]) -> list[dict]:
    """One from each mechanism in turn, so every mechanism gets an equal share."""
    piles: dict[str, list] = {}
    for r in rows:
        piles.setdefault(r["mechanism"], []).append(r)
    rounds = itertools.zip_longest(*piles.values())
    return [r for group in rounds for r in group if r is not None]


def compare(run: Path, ratings: list[dict]) -> int:
    scored = {tuple(r[k] for k in KEY): r for r in load_rows(run.with_suffix(".scored.jsonl"))}
    pairs = [(r, scored[tuple(r[k] for k in KEY)]) for r in ratings if tuple(r[k] for k in KEY) in scored]
    if len(pairs) < 5:
        print("need at least 5 rated items that are also scored")
        return 1
    mine = np.array([r["value"] for r, _ in pairs], dtype=float)
    judge = np.array([s["value"] for _, s in pairs], dtype=float)
    r_of = lambda a, b: np.corrcoef(a, b)[0, 1] if np.std(a) > 0 and np.std(b) > 0 else float("nan")
    print(f"items: {len(pairs)}")
    print(f"your value vs judge value: r = {r_of(mine, judge):+.2f}, "
          f"mean gap (judge - you) = {np.mean(judge - mine):+.2f}")
    for label, keep in (("judge 4 or lower", judge <= 4), ("judge above 4", judge > 4)):
        if keep.any():
            print(f"  {label}: {keep.sum()} items, your mean value {mine[keep].mean():.2f}, judge mean {judge[keep].mean():.2f}")
    gate = np.array([s["gate"] for _, s in pairs])
    ok = mine >= 3
    print(f"gate: judge passed {gate.sum()}, of which you rated 3 or more: {(gate & ok).sum()}; "
          f"judge failed {(~gate).sum()}, of which you rated below 3: {(~gate & ~ok).sum()}")
    mine_nov = np.array([r["novelty"] for r, _ in pairs], dtype=float)
    for field in ("known_distance", "default_distance", "surprisal"):
        if all(field in s for _, s in pairs):
            x = np.array([s[field] for _, s in pairs], dtype=float)
            print(f"your novelty vs {field.replace('_', ' ')}: r = {r_of(mine_nov, x):+.2f}")
    far = [(r, s) for r, s in pairs if abs(s["value"] - r["value"]) >= 2]
    if far:
        print(f"\nlargest disagreements on value ({len(far)}):")
        for r, s in far:
            print(f"  you {r['value']}, judge {s['value']:.2f}  {s['task']} {s['mechanism']} #{s['sample']}: {s['text'][:110]}...")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--n", type=int, default=30)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--compare", action="store_true")
    ap.add_argument("--spread", action="store_true",
                    help="take half of the items from answers the judge scored 4 or lower")
    args = ap.parse_args(argv)

    run = Path(args.run)
    out = run.with_suffix(".ratings.jsonl")
    ratings = load_rows(out)
    if args.compare:
        return compare(run, ratings)

    rated = {tuple(r[k] for k in KEY) for r in ratings}
    rows = [r for r in load_rows(run) if tuple(r[k] for k in KEY) not in rated]
    random.Random(args.seed).shuffle(rows)
    if args.spread:
        judged = {tuple(r[k] for k in KEY): r["value"] for r in load_rows(run.with_suffix(".scored.jsonl"))}
        low = deal([r for r in rows if judged.get(tuple(r[k] for k in KEY), 5) <= 4])
        high = deal([r for r in rows if judged.get(tuple(r[k] for k in KEY), 5) > 4])
        rows = low[: args.n // 2] + high[: args.n - min(len(low), args.n // 2)]
    else:
        rows = deal(rows)[: args.n]
    random.Random(args.seed + 1).shuffle(rows)
    briefs = {t.id: t.prompt for t in load_tasks("all")}
    print("Rate each answer. value: is it worth developing? novelty: how unexpected is it to you?\n")
    with out.open("a") as f:
        for i, r in enumerate(rows[: args.n], 1):
            print(f"[{i}/{min(args.n, len(rows))}] {briefs[r['task']]}\n\n  {r['text']}\n")
            value = ask("value")
            novelty = ask("novelty") if value is not None else None
            if novelty is None:
                break
            f.write(json.dumps({**{k: r[k] for k in KEY}, "value": value, "novelty": novelty}) + "\n")
            f.flush()
            print()
    print(f"saved to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
