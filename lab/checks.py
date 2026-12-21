"""Score one or more batches together. Run: python3 lab/checks.py batch1 batch2

All plain calls at default effort, from every batch named, form the pool of a world and model.

  A. Chance rate: each plain call is scored against the other plain calls of its cell.
  B. Each arm scored against ALL plain calls of the cell: right answers, calls with an original
     claim, calls beyond routine search, output tokens, calls whose claims are one chain of refinements.
  C. Distinct discoveries: original claims grouped by the set of objects where they beat the pool.
  D. Mechanism-level test: objects where an arm beats the pool AND every arm from earlier batches.
  E. Fisher's exact test on calls (the independent unit), one-sided, pooled over worlds.
"""
import json
import os
import sys
from math import comb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claims import extract_claims  # noqa: E402
from envelope import cached_envelope  # noqa: E402
from run import K, RESULTS, ROOT, TASKS  # noqa: E402
from score import envelope, judge, tighter_at  # noqa: E402
from worlds import WORLDS  # noqa: E402


def fisher_one_sided(a, n1, b, n2):
    """P(at least `a` hits in group 1) when a+b hits fall at random among n1+n2 calls."""
    hits, total = a + b, n1 + n2
    return sum(comb(n1, x) * comb(n2, hits - x) for x in range(a, min(n1, hits) + 1)
               if 0 <= hits - x <= n2) / comb(total, hits)


def load(batches):
    recs, order = {}, {}
    for bi, batch in enumerate(batches):
        for line in open(os.path.join(RESULTS, f"{batch}.jsonl")):
            r = json.loads(line)
            if not r["reply"].get("is_error") and r["reply"].get("result"):
                r["batch"], r["batch_index"] = batch, bi
                recs[r["id"]] = r
    return list(recs.values())


def tokens(r):
    return r["reply"]["usage"]["output_tokens"] + sum(s["usage"]["output_tokens"] for s in r.get("stages", []))


def cost(r):
    return (r["reply"].get("total_cost_usd") or 0) + sum(s.get("total_cost_usd") or 0 for s in r.get("stages", []))


def main(batches):
    recs = load(batches)
    for b in batches:
        rs = [r for r in recs if r["batch"] == b]
        models = sorted({m for r in rs for m in r["reply"].get("modelUsage", {})})
        print(f"{b}: {len(rs)} usable answers, cost at API prices ${sum(cost(r) for r in rs):.2f}, models {models}")
    tests = {}
    for world_name in sorted({r["world"] for r in recs}):
        world = WORLDS[world_name]()
        target, op = TASKS[world_name]
        n = len(world.objects)
        search_env, _ = cached_envelope(world, target, op, os.path.join(ROOT, "lab", "cache"))
        for model in sorted({r["model"] for r in recs if r["world"] == world_name}):
            cell = [r for r in recs if r["world"] == world_name and r["model"] == model]
            calls = {}
            for r in sorted(cell, key=lambda r: (r["batch_index"], r["condition"], r["sample"])):
                claims = []
                for t in extract_claims(r["reply"]["result"], K):
                    j, vec = judge(t, world, target, op)
                    claims.append((j["text"], j["status"] == "true", vec, j))
                calls.setdefault(r["condition"], []).append(dict(
                    id=r["id"], tokens=tokens(r), claims=claims, batch_index=r["batch_index"]))
            plain = calls.pop("plain")

            def env_of(call_list):
                return envelope([v for c in call_list for (_, ok, v, _) in c["claims"] if ok], op)

            def original(call, env):
                return [set(tighter_at(v, env, op)) if ok else set() for (_, ok, v, _) in call["claims"]]

            def beyond(call):
                return any(ok and tighter_at(v, search_env, op) for (_, ok, v, _) in call["claims"])

            def one_chain(call):
                tv = [v for (_, ok, v, _) in call["claims"] if ok]
                return all(all(a <= b + 1e-9 for a, b in zip(x, y)) or all(b <= a + 1e-9 for a, b in zip(x, y))
                           for i, x in enumerate(tv) for y in tv[i + 1:])

            def line(name, cs, n_orig):
                cl = [c for call in cs for c in call["claims"]]
                true = [c for c in cl if c[1]]
                gaps = sorted(c[3]["median_gap"] for c in true)
                return (f"{name:18s} answers {len(cs):2d} | right {len(true)}/{len(cs) * K} | "
                        f"calls with original {n_orig}/{len(cs)} | beyond search {sum(beyond(c) for c in cs)}/{len(cs)} | "
                        f"one idea {sum(one_chain(c) for c in cs)}/{len(cs)} | "
                        f"median gap {gaps[len(gaps) // 2] if gaps else '-'} | "
                        f"tokens {round(sum(c['tokens'] for c in cs) / len(cs))}")

            print(f"\n===== {world_name} / {model}")
            loo = [any(original(c, env_of(plain[:i] + plain[i + 1:]))) for i, c in enumerate(plain)]
            print(line("plain", plain, sum(loo)))
            full_env = env_of(plain)
            groups, arm_env = {}, {}
            for cond, cs in calls.items():
                hits = [any(original(c, full_env)) for c in cs]
                print(line(cond, cs, sum(hits)))
                arm_env[cond] = (env_of(cs), cs[0]["batch_index"])
                for c in cs:
                    for (text, ok, v, _), s in zip(c["claims"], original(c, full_env)):
                        if s:
                            best = max(s, key=lambda i: abs(v[i] - full_env[i]))
                            groups.setdefault(frozenset(s), []).append(
                                (cond, c["id"], text, world.objects[best]["label"],
                                 world.objects[best][target], v[best], full_env[best]))
                tests.setdefault((model, cond), []).append((sum(hits), len(cs), sum(loo), len(plain)))
            # C. distinct discoveries
            for s, items in sorted(groups.items(), key=lambda kv: -len(kv[0])):
                where = {}
                for c, i, *_ in items:
                    where.setdefault(c, set()).add(i)
                cond, cid, text, label, tv, bound, ref = items[0]
                print(f"C. beats the pool on {len(s)} of {n} objects ({len(s) / n:.2%}): "
                      + ", ".join(f"{c} in {len(ids)} calls" for c, ids in sorted(where.items())))
                print(f"     e.g. {text}")
                print(f"     witness {label}: actual {tv}, this bound {bound:.4g}, best plain bound {ref:.4g}")
            # D. mechanism-level test
            for cond, (env, bi) in arm_env.items():
                if env is None:
                    continue
                earlier = [e for c, (e, b) in arm_env.items() if b < bi and e is not None]
                others = [e for c, (e, b) in arm_env.items() if c != cond and e is not None]
                ref_e = envelope([full_env] + earlier, op)
                ref_o = envelope([full_env] + others, op)
                print(f"D. {cond:18s} beats plain on {len(tighter_at(env, full_env, op))} objects; "
                      f"beats plain and earlier batches' arms on {len(tighter_at(env, ref_e, op))}; "
                      f"beats plain and every other arm on {len(tighter_at(env, ref_o, op))}")

    print("\nE. Fisher's exact test, one-sided, calls pooled over worlds (arm against plain)")
    for (model, cond), parts in sorted(tests.items()):
        a, n1, b, n2 = (sum(p[i] for p in parts) for i in range(4))
        print(f"   {model:7s} {cond:18s} {a}/{n1} against plain {b}/{n2}: p = {fisher_one_sided(a, n1, b, n2):.3f}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["batch1"])
