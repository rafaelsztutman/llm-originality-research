"""Test the metrics against the known-answer set in data/calibration/calibration.yaml.

    uv run python -m engine.calibrate

Checks:
  1 separation   unusual answers score as more novel than cliches
  2 value gate   word salad and nonsense look novel but fail the judge's gate,
                 while cliches and unusual answers pass it
  3 paraphrase   rewording an idea barely moves its novelty score
  4 word task    unrelated word lists score higher than related ones
  5, 6           the same separation and rewording checks for surprisal (--surprisal)
  7, 8           the same for known distance, when known-ideas pools exist
Exit code is 0 only if all four pass.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import yaml

from . import mechanisms
from .metrics.dat import dat_score
from .known import gist, known_pool
from .metrics.embedding_novelty import KNOWN_K, knn_distance
from .metrics.judge import JUDGE_MODEL, judge
from .models import Ctx, embed, get_client, stable_seed
from .tasks import load_tasks

ROOT = Path(__file__).resolve().parent.parent
RELATED = ["cat", "dog", "kitten", "puppy", "hamster", "rabbit", "pet"]
UNRELATED = ["volcano", "invoice", "lullaby", "hinge", "senate", "pollen", "algebra"]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="ollama:qwen3.6:35b-a3b")
    ap.add_argument("--pool", type=int, default=20, help="plain answers per task for the reference pool")
    ap.add_argument("--judge", default=JUDGE_MODEL)
    ap.add_argument("--surprisal", action="store_true", help="also test the surprisal metric (checks 5 and 6)")
    args = ap.parse_args(argv)

    cal = yaml.safe_load((ROOT / "data" / "calibration" / "calibration.yaml").read_text())
    tasks = {t.id: t for t in load_tasks("all")}
    client, judge_client = get_client(args.model), get_client(args.judge)
    results = {}

    nov, verdict = {}, {}  # (task, kind, index) -> novelty / judge scores
    for tid, items in cal.items():
        task = tasks[tid]
        pool = embed([
            mechanisms.get("baseline")(task, Ctx(client, stable_seed(tid, "baseline", s)))
            for s in range(args.pool)
        ])
        entries = (
            [("cliche", i, t) for i, t in enumerate(items["cliche"])]
            + [("unusual", i, t) for i, t in enumerate(items["unusual"])]
            + [("para_cliche", 0, items["paraphrase"]["cliche"]),
               ("para_unusual", items["paraphrase"]["unusual_index"], items["paraphrase"]["unusual"]),
               ("salad", 0, items["salad"]), ("nonsense", 0, items["nonsense"])]
        )
        E = embed([t for _, _, t in entries])
        for (kind, i, text), e in zip(entries, E):
            nov[tid, kind, i] = knn_distance(e, pool)
            verdict[tid, kind, i] = judge(judge_client, task.prompt, text)
        print(f"{tid}: scored {len(entries)} items against {args.pool} plain answers", flush=True)

    def vals(kind, table=nov, field=None):
        return [v if field is None else v[field] for (t, k, i), v in table.items() if k == kind]

    print("\nNovelty (default distance) by kind:")
    for kind in ("cliche", "unusual", "salad", "nonsense"):
        v = vals(kind)
        print(f"  {kind:9s} mean {np.mean(v):.3f}  min {np.min(v):.3f}  max {np.max(v):.3f}")

    # 1 separation: chance that an unusual answer outscores a cliche for the same task
    wins = [nov[t, "unusual", i] > nov[t, "cliche", j] for t in cal for i in range(3) for j in range(3)]
    auc = float(np.mean(wins))
    results["1 separation"] = auc >= 0.8
    print(f"\n1 separation: unusual beats cliche in {100 * auc:.0f}% of same-task pairs (need 80%)")

    # 2 value gate
    junk_gate = vals("salad", verdict, "gate") + vals("nonsense", verdict, "gate")
    real_gate = vals("cliche", verdict, "gate") + vals("unusual", verdict, "gate")
    junk_novel = np.mean(vals("salad") + vals("nonsense")) > np.mean(vals("cliche"))
    results["2 value gate"] = not any(junk_gate) and np.mean(real_gate) >= 0.8
    print(f"2 value gate: junk passing {sum(junk_gate)}/{len(junk_gate)} (need 0), "
          f"real answers passing {sum(real_gate)}/{len(real_gate)} (need 80%); "
          f"junk scores as more novel than cliches: {junk_novel}")
    print(f"   judge value: cliche {np.mean(vals('cliche', verdict, 'value')):.2f}, "
          f"unusual {np.mean(vals('unusual', verdict, 'value')):.2f}, "
          f"nonsense {np.mean(vals('nonsense', verdict, 'value')):.2f}, "
          f"salad {np.mean(vals('salad', verdict, 'value')):.2f}")

    # 3 paraphrase stability, relative to the cliche-unusual gap
    gap = np.mean(vals("unusual")) - np.mean(vals("cliche"))
    shifts = [abs(nov[t, "para_cliche", 0] - nov[t, "cliche", 0]) for t in cal]
    shifts += [abs(nov[t, "para_unusual", cal[t]["paraphrase"]["unusual_index"]]
                   - nov[t, "unusual", cal[t]["paraphrase"]["unusual_index"]]) for t in cal]
    results["3 paraphrase"] = max(shifts) < 0.5 * gap
    print(f"3 paraphrase: largest shift from rewording {max(shifts):.3f}, mean {np.mean(shifts):.3f}; "
          f"cliche-unusual gap {gap:.3f} (need largest shift under half the gap)")

    # 4 word task
    rel, unrel = dat_score(RELATED), dat_score(UNRELATED)
    results["4 word task"] = unrel > rel + 5
    print(f"4 word task: related words {rel:.1f}, unrelated words {unrel:.1f} (need unrelated higher by 5)")

    if all(known_pool(t) for t in cal):
        kn = {}
        for tid, items in cal.items():
            P = embed(known_pool(tid))
            p_ = items["paraphrase"]
            texts = (
                [("cliche", i, t) for i, t in enumerate(items["cliche"])]
                + [("unusual", i, t) for i, t in enumerate(items["unusual"])]
                + [("para_cliche", 0, p_["cliche"]), ("para_unusual", p_["unusual_index"], p_["unusual"]),
                   ("salad", 0, items["salad"]), ("nonsense", 0, items["nonsense"])]
            )
            gists = [gist(client, t) for _, _, t in texts]
            for (kind, i, _), e in zip(texts, embed(gists)):
                kn[tid, kind, i] = knn_distance(e, P, k=KNOWN_K)
        print("\nKnown distance by kind: " + ", ".join(
            f"{k} {np.mean(vals(k, kn)):.3f}" for k in ("cliche", "unusual", "nonsense", "salad")))
        wins = [kn[t, "unusual", i] > kn[t, "cliche", j] for t in cal for i in range(3) for j in range(3)]
        results["7 known separation"] = float(np.mean(wins)) >= 0.8
        print(f"7 known separation: unusual beats cliche in {100 * np.mean(wins):.0f}% of same-task pairs (need 80%)")
        kgap = np.mean(vals("unusual", kn)) - np.mean(vals("cliche", kn))
        kshift = [abs(kn[t, "para_cliche", 0] - kn[t, "cliche", 0]) for t in cal]
        kshift += [abs(kn[t, "para_unusual", cal[t]["paraphrase"]["unusual_index"]]
                       - kn[t, "unusual", cal[t]["paraphrase"]["unusual_index"]]) for t in cal]
        results["8 known paraphrase"] = max(kshift) < 0.5 * kgap
        print(f"8 known paraphrase: largest shift from rewording {max(kshift):.3f}, mean {np.mean(kshift):.3f}; "
              f"cliche-unusual gap {kgap:.3f} (need largest shift under half the gap)")

    if args.surprisal:
        from .metrics.surprisal import answer_surprisal

        sur = {}
        for tid, items in cal.items():
            p = items["paraphrase"]
            texts = (
                [("cliche", i, t) for i, t in enumerate(items["cliche"])]
                + [("unusual", i, t) for i, t in enumerate(items["unusual"])]
                + [("para_cliche", 0, p["cliche"]), ("para_unusual", p["unusual_index"], p["unusual"]),
                   ("salad", 0, items["salad"]), ("nonsense", 0, items["nonsense"])]
            )
            for kind, i, text in texts:
                sur[tid, kind, i] = answer_surprisal(tasks[tid].prompt, text)
        print("\nSurprisal (nats per token) by kind: " + ", ".join(
            f"{k} {np.mean(vals(k, sur)):.2f}" for k in ("cliche", "unusual", "nonsense", "salad")))
        wins = [sur[t, "unusual", i] > sur[t, "cliche", j] for t in cal for i in range(3) for j in range(3)]
        results["5 surprisal separation"] = float(np.mean(wins)) >= 0.8
        print(f"5 surprisal separation: unusual beats cliche in {100 * np.mean(wins):.0f}% of same-task pairs (need 80%)")
        sgap = np.mean(vals("unusual", sur)) - np.mean(vals("cliche", sur))
        sshift = [abs(sur[t, "para_cliche", 0] - sur[t, "cliche", 0]) for t in cal]
        sshift += [abs(sur[t, "para_unusual", cal[t]["paraphrase"]["unusual_index"]]
                       - sur[t, "unusual", cal[t]["paraphrase"]["unusual_index"]]) for t in cal]
        results["6 surprisal paraphrase"] = max(sshift) < 0.5 * sgap
        print(f"6 surprisal paraphrase: largest shift from rewording {max(sshift):.2f}, mean {np.mean(sshift):.2f}; "
              f"cliche-unusual gap {sgap:.2f} (need largest shift under half the gap)")

    print()
    for name, ok in results.items():
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    return 0 if all(results.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
