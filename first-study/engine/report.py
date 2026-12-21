"""Report a scored run: per-mechanism effects against both baselines, with intervals.

    uv run python -m engine.report data/runs/round1.scored.jsonl

Prints a table per model and writes <run>.report.md and <run>.<model>.png.
A mechanism counts as working when novelty rises and value does not fall
against best_of_3, the baseline given a matched number of calls.
"""
from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

from .metrics.diversity import mean_pairwise_distance
from .models import embed
from .run import load_rows

REFS = ("baseline", "best_of_3")


def by_task(rows, mechanism, field):
    """{task: array of values} for one mechanism."""
    out = defaultdict(list)
    for r in rows:
        if r["mechanism"] == mechanism and r.get(field) is not None:
            out[r["task"]].append(float(r[field]))
    return {t: np.array(v) for t, v in out.items()}


def diff(m: dict, ref: dict, n_boot: int = 2000, seed: int = 0):
    """Mean over tasks of (mechanism mean - reference mean), with a 95% bootstrap
    interval that resamples tasks and then samples within each task."""
    tasks = sorted(set(m) & set(ref))
    if not tasks:
        return None
    point = float(np.mean([m[t].mean() - ref[t].mean() for t in tasks]))
    rng = np.random.default_rng(seed)
    boots = []
    for _ in range(n_boot):
        picked = rng.choice(len(tasks), len(tasks))
        boots.append(np.mean([
            rng.choice(m[tasks[i]], len(m[tasks[i]])).mean()
            - rng.choice(ref[tasks[i]], len(ref[tasks[i]])).mean()
            for i in picked
        ]))
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return point, float(lo), float(hi)


def fmt(d) -> str:
    if d is None:
        return "-"
    p, lo, hi = d
    mark = "*" if lo > 0 or hi < 0 else ""
    return f"{p:+.3f} [{lo:+.3f}, {hi:+.3f}]{mark}"


def set_diversity(rows, mechanism) -> float:
    groups = defaultdict(list)
    for r in rows:
        if r["mechanism"] == mechanism:
            groups[r["task"]].append(r["text"])
    vals = [mean_pairwise_distance(embed(texts)) for texts in groups.values() if len(texts) > 1]
    return float(np.mean(vals)) if vals else float("nan")


def report_model(rows, model) -> tuple[str, dict]:
    rows = [r for r in rows if r["model"] == model]
    names = list(dict.fromkeys(r["mechanism"] for r in rows))
    has_value = any("value" in r for r in rows)
    lines = [f"### {model}", ""]
    head = ["mechanism", "n", "calls", "default dist", "vs baseline", "vs best_of_3", "consensus dist", "diversity"]
    has_known = any("known_distance" in r for r in rows)
    if has_known:
        head += ["known dist", "known vs best_of_3"]
    has_surprisal = any("surprisal" in r for r in rows)
    if has_surprisal:
        head += ["surprisal", "surprisal vs best_of_3"]
    if has_value:
        head += ["value", "value vs baseline", "value vs best_of_3", "gate pass", "novel and good"]
    lines +=["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    points = {}
    # "novel and good": beyond the 90th percentile of plain answers to the same task
    # on the widest novelty measure available, passing the gate, with value >= 4
    field = "known_distance" if has_known else "default_distance"
    plain = by_task(rows, "baseline", field)
    cut = {t: float(np.percentile(v, 90)) for t, v in plain.items()}
    for name in names:
        mine = [r for r in rows if r["mechanism"] == name]
        nov = by_task(rows, name, "default_distance")
        allnov = np.concatenate(list(nov.values()))
        cells = [
            name, str(len(mine)), f"{np.mean([r['calls'] for r in mine]):.0f}",
            f"{allnov.mean():.3f}",
            *(fmt(diff(nov, by_task(rows, ref, "default_distance"))) if name != ref else "-" for ref in REFS),
            f"{np.mean([r['consensus_distance'] for r in mine]):.3f}",
            f"{set_diversity(rows, name):.3f}",
        ]
        if has_known:
            kn = by_task(rows, name, "known_distance")
            cells += [
                f"{np.concatenate(list(kn.values())).mean():.3f}",
                fmt(diff(kn, by_task(rows, "best_of_3", "known_distance"))) if name != "best_of_3" else "-",
            ]
        if has_surprisal:
            sur = by_task(rows, name, "surprisal")
            cells += [
                f"{np.concatenate(list(sur.values())).mean():.2f}",
                fmt(diff(sur, by_task(rows, "best_of_3", "surprisal"))) if name != "best_of_3" else "-",
            ]
        if has_value:
            val = by_task(rows, name, "value")
            allval = np.concatenate(list(val.values()))
            cells += [
                f"{allval.mean():.2f}",
                *(fmt(diff(val, by_task(rows, ref, "value"))) if name != ref else "-" for ref in REFS),
                f"{100 * np.mean([r['gate'] for r in mine]):.0f}%",
                f"{100 * np.mean([r[field] > cut[r['task']] and r['gate'] and r['value'] >= 4 for r in mine]):.0f}%",
            ]
            x = np.mean([r[field] for r in mine if field in r])
            points[name] = (x, allval.mean())
        lines.append("| " + " | ".join(cells) + " |")
    lines += ["", "Differences are mean over tasks with a 95% bootstrap interval; * marks an interval that excludes zero. "
              f"'Novel and good' uses {field.replace('_', ' ')}.", ""]
    return "\n".join(lines), points, field


def plot(points: dict, title: str, path: Path, field: str = "default_distance") -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(7, 5))
    for name, (x, y) in points.items():
        ref = name in REFS
        ax.scatter(x, y, s=70, color="#888888" if ref else "#2a6fbb", zorder=3)
        ax.annotate(name, (x, y), textcoords="offset points", xytext=(7, 5), fontsize=9)
    ax.set_xlabel(f"novelty (mean {field.replace('_', ' ')})")
    ax.set_ylabel("value (judge, 1 to 5)")
    ax.set_title(title)
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("scored")
    args = ap.parse_args(argv)
    path = Path(args.scored)
    rows = load_rows(path)
    parts = []
    for model in dict.fromkeys(r["model"] for r in rows):
        text, points, field = report_model(rows, model)
        parts.append(text)
        if points:
            safe = model.replace(":", "_").replace("/", "_")
            plot(points, model, path.with_name(f"{path.stem}.{safe}.png"), field)
    out = path.with_suffix(".report.md")
    out.write_text("\n".join(parts))
    print("\n".join(parts))
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
