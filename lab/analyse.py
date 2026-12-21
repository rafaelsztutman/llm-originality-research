"""Score a finished batch. Run: python3 lab/analyse.py batch1

For each world and model:
  - the first POOL_N plain calls form the reference pool (the model's default answers);
  - the remaining plain calls are held out, and give the rate at which plain answers
    look original against other plain answers by chance;
  - each mechanism's answers are scored against the same pool.

A claim is
  true      if it holds on every object;
  original  if it is true and strictly tighter than every true pool claim on at least one object;
  beyond    if it is true and strictly tighter than the routine-search envelope on at least one object.
"""
import json
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claims import extract_claims  # noqa: E402
from envelope import cached_envelope  # noqa: E402
from run import K, RESULTS, ROOT, TASKS  # noqa: E402
from score import envelope, judge  # noqa: E402
from worlds import WORLDS  # noqa: E402

POOL_N = 8


def load(batch):
    recs = {}
    for line in open(os.path.join(RESULTS, f"{batch}.jsonl")):
        r = json.loads(line)
        if not r["reply"].get("is_error") and r["reply"].get("result"):
            recs[r["id"]] = r
    return list(recs.values())


def summarise(calls):
    """calls: list of lists of judged claims (one inner list per model call)."""
    claims = [c for call in calls for c in call]
    true = [c for c in claims if c["status"] == "true"]
    n = len(claims) or 1
    return dict(
        calls=len(calls), claims=len(claims),
        true=len(true) / n,
        original=sum(1 for c in true if c.get("tighter_pool", 0) > 0) / n,
        beyond=sum(1 for c in true if c.get("tighter_search", 0) > 0) / n,
        calls_with_original=sum(1 for call in calls
                                if any(c["status"] == "true" and c.get("tighter_pool", 0) > 0 for c in call))
        / (len(calls) or 1),
        median_gap=statistics.median([c["median_gap"] for c in true]) if true else None,
        distinct_true=len({c["fingerprint"] for c in true}),
        n_true=len(true),
    )


def analyse(batch, out=print):
    recs = load(batch)
    judged_path = os.path.join(RESULTS, f"{batch}_judged.jsonl")
    rows, judged_out = [], open(judged_path, "w")
    cost = sum(r["reply"].get("total_cost_usd") or 0 for r in recs)
    for world_name in sorted({r["world"] for r in recs}):
        world = WORLDS[world_name]()
        target, op = TASKS[world_name]
        search_env, _ = cached_envelope(world, target, op, os.path.join(ROOT, "lab", "cache"))
        for model in sorted({r["model"] for r in recs if r["world"] == world_name}):
            cell = [r for r in recs if r["world"] == world_name and r["model"] == model]
            plain = sorted((r for r in cell if r["condition"] == "plain"), key=lambda r: r["sample"])
            pool_recs, held = plain[:POOL_N], plain[POOL_N:]

            def texts(r):
                found = extract_claims(r["reply"]["result"], K)
                return found + ["(missing)"] * (K - len(found))

            pool_vecs, pool_judged = [], []
            for r in pool_recs:
                call = []
                for t in texts(r):
                    j, vec = judge(t, world, target, op, refs={"search": search_env})
                    call.append(j)
                    if j["status"] == "true":
                        pool_vecs.append(vec)
                    judged_out.write(json.dumps(dict(id=r["id"], arm="pool", **j)) + "\n")
                pool_judged.append(call)
            pool_env = envelope(pool_vecs, op)
            refs = {"pool": pool_env, "search": search_env}

            arms = {"plain, held out": held}
            for cond in sorted({r["condition"] for r in cell} - {"plain"}):
                arms[cond] = sorted((r for r in cell if r["condition"] == cond), key=lambda r: r["sample"])
            rows.append((world_name, model, "pool (plain)", summarise(pool_judged)))
            for arm, arm_recs in arms.items():
                calls = []
                for r in arm_recs:
                    call = [judge(t, world, target, op, refs=refs)[0] for t in texts(r)]
                    for j in call:
                        judged_out.write(json.dumps(dict(id=r["id"], arm=arm, **j)) + "\n")
                    calls.append(call)
                rows.append((world_name, model, arm, summarise(calls)))
    judged_out.close()

    out(f"{batch}: {len(recs)} usable calls, API-equivalent cost ${cost:.2f}")
    out(f"{'world':10s} {'model':7s} {'arm':16s} {'calls':>5s} {'claims':>6s} {'true':>6s} "
        f"{'original':>8s} {'beyond':>7s} {'call>=1':>7s} {'gap':>6s} {'distinct':>8s}")
    for world_name, model, arm, s in rows:
        gap = "-" if s["median_gap"] is None else f"{s['median_gap']:.2f}"
        orig = "-" if arm.startswith("pool") else f"{s['original']:.0%}"
        c1 = "-" if arm.startswith("pool") else f"{s['calls_with_original']:.0%}"
        out(f"{world_name:10s} {model:7s} {arm:16s} {s['calls']:5d} {s['claims']:6d} {s['true']:6.0%} "
            f"{orig:>8s} {s['beyond']:7.0%} {c1:>7s} {gap:>6s} {s['distinct_true']:3d}/{s['n_true']:<3d}")
    out(f"every judged claim, with its counterexample or witness: {judged_path}")
    return rows


if __name__ == "__main__":
    analyse(sys.argv[1] if len(sys.argv) > 1 else "batch1")
