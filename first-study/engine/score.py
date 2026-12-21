"""Score a run: novelty against the default-answer pools, and value from the judge.

    uv run python -m engine.score data/runs/round1.jsonl

Writes data/runs/round1.scored.jsonl with these fields added to each row:
    default_distance    distance from the same model's plain answers to the task
    consensus_distance  distance from every model's plain answers to the task
    gist                the answer reduced to one line
    known_distance      distance from the gist to the nearest idea in the task's known-ideas pool
    fit, coherence, worth, value, gate   from the judge
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from .known import GIST_MODEL, gist, known_pool
from .metrics.embedding_novelty import KNOWN_K, knn_distance
from .metrics.judge import JUDGE_MODEL, judge
from .models import embed, get_client
from .run import load_rows
from .tasks import load_tasks


def add_novelty(rows: list[dict]) -> None:
    """Adds the two distances in place. A plain answer is never compared with itself."""
    E = embed([r["text"] for r in rows])
    by_task = defaultdict(list)
    for i, r in enumerate(rows):
        if r["mechanism"] == "baseline":
            by_task[r["task"]].append(i)
    for i, r in enumerate(rows):
        pool_all = [j for j in by_task[r["task"]] if j != i]
        pool_own = [j for j in pool_all if rows[j]["model"] == r["model"]]
        r["default_distance"] = knn_distance(E[i], E[pool_own])
        r["consensus_distance"] = knn_distance(E[i], E[pool_all])


def add_known_distance(rows: list[dict]) -> None:
    """Distance from each answer's gist to the nearest known idea for its task."""
    todo = [r for r in rows if r.get("gist")]
    if not todo:
        return
    G = embed([r["gist"] for r in todo])
    pools = {}
    for r, g in zip(todo, G):
        if r["task"] not in pools:
            ideas = known_pool(r["task"])
            pools[r["task"]] = embed(ideas) if ideas else None
        if pools[r["task"]] is not None:
            r["known_distance"] = knn_distance(g, pools[r["task"]], k=KNOWN_K)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--judge", default=JUDGE_MODEL)
    ap.add_argument("--no-judge", action="store_true")
    ap.add_argument("--gist-model", default=GIST_MODEL)
    ap.add_argument("--no-gist", action="store_true", help="skip known distance")
    ap.add_argument("--surprisal", action="store_true",
                    help="add surprisal; run only when no large Ollama model is loaded")
    args = ap.parse_args(argv)

    path = Path(args.run)
    rows = load_rows(path)
    for r in rows:
        r.pop("trace", None)
    briefs = {t.id: t.prompt for t in load_tasks("all")}

    # Order matters on a 32 GB machine: the scorer, then everything that needs
    # the large Ollama model, then everything that needs the embedding model.
    if args.surprisal:
        import gc

        import mlx.core as mx

        from .metrics import surprisal as S

        for r in rows:
            r["surprisal"] = S.answer_surprisal(briefs[r["task"]], r["text"])
        print(f"surprisal added to {len(rows)} rows", flush=True)
        S._scorer.cache_clear()
        gc.collect()
        mx.clear_cache()

    if not args.no_gist and any(known_pool(t) for t in {r["task"] for r in rows}):
        client = get_client(args.gist_model)
        for n, r in enumerate(rows, 1):
            if known_pool(r["task"]):
                r["gist"] = gist(client, r["text"])
            if n % 200 == 0:
                print(f"gists {n}/{len(rows)}", flush=True)

    if not args.no_judge:
        client = get_client(args.judge)
        for n, r in enumerate(rows, 1):
            r.update(judge(client, briefs[r["task"]], r["text"]))
            if n % 200 == 0:
                print(f"judged {n}/{len(rows)}", flush=True)

    add_novelty(rows)
    add_known_distance(rows)

    out = path.with_suffix(".scored.jsonl")
    out.write_text("".join(json.dumps(r) + "\n" for r in rows))
    print(f"wrote {out} ({len(rows)} rows)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
