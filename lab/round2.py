"""Round 2 of the population loop: per call, original against plain, and against plain plus round 1
(population and population_keep answers of batches 11 and 12)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "lab"))
from checks import load, tokens, cost  # noqa
from claims import extract_claims  # noqa
from run import K, TASKS  # noqa
from score import envelope, judge, tighter_at  # noqa
from worlds import WORLDS  # noqa

recs = load(["batch1", "batch10", "batch11", "batch12", "batch13"])
for wn in ("integers", "tictactoe"):
    world = WORLDS[wn](); target, op = TASKS[wn]; n = len(world.objects)
    for model in ("opus", "sonnet"):
        def vals(conds):
            out = []
            for r in recs:
                if r["world"] == wn and r["model"] == model and r["condition"] in conds:
                    cl = []
                    for t in extract_claims(r["reply"]["result"], K):
                        j, v = judge(t, world, target, op)
                        cl.append((j["text"], j["status"] == "true", v))
                    out.append((r, cl))
            return out
        plain = vals({"plain"}); r1 = vals({"population", "population_keep"}); r2 = vals({"population_r2"})
        penv = envelope([v for _, cl in plain for (_, ok, v) in cl if ok], op)
        r1env = envelope([penv] + [v for _, cl in r1 for (_, ok, v) in cl if ok], op)
        r1_beyond = len(tighter_at(envelope([v for _, cl in r1 for (_, ok, v) in cl if ok], op), penv, op))
        o_p = sum(any(ok and tighter_at(v, penv, op) for (_, ok, v) in cl) for _, cl in r2)
        o_r1 = sum(any(ok and tighter_at(v, r1env, op) for (_, ok, v) in cl) for _, cl in r2)
        right = sum(ok for _, cl in r2 for (_, ok, _) in cl)
        wid, wt = 0, "-"
        for _, cl in r2:
            for (t, ok, v) in cl:
                if ok and len(tighter_at(v, r1env, op)) > wid:
                    wid, wt = len(tighter_at(v, r1env, op)), t
        r2env = envelope([v for _, cl in r2 for (_, ok, v) in cl if ok], op)
        beyond = len(tighter_at(r2env, r1env, op)) if r2env is not None else 0
        c = sum(cost(r) for r, _ in r2) / max(len(r2), 1)
        print(f"{wn}/{model}: r2 {len(r2)} calls, orig vs plain {o_p}, vs plain+r1 {o_r1}, right {right}/{len(r2)*K}, "
              f"round1 beyond plain {r1_beyond}/{n}, r2 beyond plain+r1 {beyond}/{n}, widest {wid} | {wt[:80]}  ${c:.2f}")
