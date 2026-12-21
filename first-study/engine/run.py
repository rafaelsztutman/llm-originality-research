"""Run tasks x mechanisms x models x samples and append results to a JSONL file.

    uv run python -m engine.run --out data/runs/round1.jsonl \
        --models ollama:qwen3.6:35b-a3b --mechanisms all --tasks tuning --samples 10

Reruns skip rows that already exist, so an interrupted run continues where it stopped.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from . import mechanisms
from .models import Ctx, EmptyReply, Pending, QuotaPause, get_client, stable_seed
from .tasks import load_tasks


MAX_EMPTY = 5


def load_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--models", required=True, help="comma-separated client specs")
    ap.add_argument("--mechanisms", default="all")
    ap.add_argument("--tasks", default="tuning")
    ap.add_argument("--samples", type=int, default=10)
    ap.add_argument("--baseline-samples", type=int, default=30,
                    help="plain answers per task; they also form the novelty reference pool")
    ap.add_argument("--no-cache", action="store_true")
    ap.add_argument("--yield-to-others", action="store_true",
                    help="stop (exit 3) when another job has a model loaded on the same server")
    args = ap.parse_args(argv)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    done = {(r["model"], r["task"], r["mechanism"], r["sample"]) for r in load_rows(out)}
    names = list(mechanisms.REGISTRY) if args.mechanisms == "all" else args.mechanisms.split(",")
    tasks = load_tasks(args.tasks)

    with out.open("a") as f:
        for spec in args.models.split(","):
            client = get_client(spec)
            client.use_cache = not args.no_cache
            empty = 0  # answers in a row that came back empty
            for name in names:
                n = args.baseline_samples if name == "baseline" else args.samples
                for task in tasks:
                    todo = [s for s in range(n) if (spec, task.id, name, s) not in done]
                    if todo and args.yield_to_others and hasattr(client, "others_loaded"):
                        others = client.others_loaded()
                        if others:
                            print(f"stopped: another job is using the model server ({', '.join(others)}).\n"
                                  "Rerun the same command to continue.", file=sys.stderr)
                            return 3
                    for s in todo:
                        ctx = Ctx(client, stable_seed(task.id, name, s), sample=s)
                        t0 = time.time()
                        try:
                            text = mechanisms.get(name)(task, ctx)
                        except EmptyReply as e:
                            print(f"skipped {spec} {task.id} {name} #{s}: {e}", file=sys.stderr)
                            empty += 1
                            if empty >= MAX_EMPTY:
                                # one empty reply is a hard prompt; a run of them is a broken server
                                print(f"stopped: {empty} answers in a row came back empty, so the model "
                                      "server is probably in a bad state. Reload the model and rerun the "
                                      "same command to continue.", file=sys.stderr)
                                return 3
                            continue
                        except (Pending, QuotaPause) as e:
                            print(f"stopped: {e}\nRerun the same command to continue.", file=sys.stderr)
                            return 2
                        empty = 0
                        row = {
                            "model": spec, "task": task.id, "mechanism": name, "sample": s,
                            "text": text, "calls": ctx.calls, "seconds": round(time.time() - t0, 1),
                            "trace": ctx.trace,
                        }
                        f.write(json.dumps(row) + "\n")
                        f.flush()
                    print(f"{spec} {name} {task.id}: {n} samples", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
