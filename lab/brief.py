"""Compact scoring. Run: python3 lab/brief.py batch1 batch2 batch3 batch4
Per world, model and arm: original calls, right answers, mean tokens, widest original claim, objects new against plain + earlier prompt arms (high-effort plain excluded). Then Fisher pooled."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "lab"))
from checks import load, tokens, cost, fisher_one_sided  # noqa
from claims import extract_claims  # noqa
from run import K, TASKS  # noqa
from score import envelope, judge, tighter_at  # noqa
from worlds import WORLDS  # noqa

batches = sys.argv[1:]
recs = load(batches)
last = len(batches) - 1
for b in batches[-1:]:
    rs = [r for r in recs if r["batch"] == b]
    print(f"{b}: {len(rs)} usable, ${sum(cost(r) for r in rs):.2f}")
pooled = {}
for wn in sorted({r["world"] for r in recs}):
    world = WORLDS[wn](); target, op = TASKS[wn]; n = len(world.objects)
    for model in sorted({r["model"] for r in recs if r["world"] == wn}):
        cell = [r for r in recs if r["world"] == wn and r["model"] == model]
        arms = {}
        for r in cell:
            cl = []
            for t in extract_claims(r["reply"]["result"], K):
                j, v = judge(t, world, target, op)
                cl.append((j["text"], j["status"] == "true", v))
            arms.setdefault(r["condition"], []).append(dict(bi=r["batch_index"], tok=tokens(r), cl=cl))
        plain = arms.pop("plain")
        penv = envelope([v for c in plain for (_, ok, v) in c["cl"] if ok], op)
        aenv = {a: (envelope([v for c in cs for (_, ok, v) in c["cl"] if ok], op), cs[0]["bi"]) for a, cs in arms.items()}
        print(f"\n== {wn}/{model}  (plain {len(plain)} calls)")
        for a, cs in sorted(arms.items(), key=lambda kv: (kv[1][0]["bi"], kv[0])):
            bi = cs[0]["bi"]
            orig = [any(ok and tighter_at(v, penv, op) for (_, ok, v) in c["cl"]) for c in cs]
            right = sum(ok for c in cs for (_, ok, _) in c["cl"])
            wid, wtxt = 0, "-"
            for c in cs:
                for (t, ok, v) in c["cl"]:
                    if ok:
                        k = len(tighter_at(v, penv, op))
                        if k > wid:
                            wid, wtxt = k, t
            env, _ = aenv[a]
            earlier = [e for x, (e, b) in aenv.items() if b < bi and e is not None and x != "plain_xhigh"]
            new = len(tighter_at(env, envelope([penv] + earlier, op), op)) if env is not None else 0
            print(f"b{bi+1} {a:16s} orig {sum(orig)}/{len(cs)} right {right}/{len(cs)*K} tok {round(sum(c['tok'] for c in cs)/len(cs))} "
                  f"widest {wid}/{n} new {new} | {wtxt[:70]}")
            p = pooled.setdefault((model, a), [0, 0])
            p[0] += sum(orig); p[1] += len(cs)
        pp = pooled.setdefault((model, "plain"), [0, 0])
        # leave-one-out for plain
        for i, c in enumerate(plain):
            e = envelope([v for d in plain[:i] + plain[i+1:] for (_, ok, v) in d["cl"] if ok], op)
            pp[0] += any(ok and tighter_at(v, e, op) for (_, ok, v) in c["cl"]); pp[1] += 1
print("\nFisher one-sided, pooled over worlds, against plain (leave-one-out)")
for (m, a), (h, nn) in sorted(pooled.items()):
    if a == "plain":
        continue
    b, n2 = pooled[(m, "plain")]
    print(f"  {m:6s} {a:16s} {h}/{nn} vs {b}/{n2}  p={fisher_one_sided(h, nn, b, n2):.3f}")
