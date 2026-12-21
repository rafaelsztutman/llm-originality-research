"""Every arm of the two bound tasks, scored as published and with rounding removed.

Both targets are whole numbers, so a bound of 3.7 says the same as a bound of 3. "floored" scores each claim
and the plain envelope after rounding both down, which removes originals that only round a plain answer.
Each arm is scored against all plain answers for its task and model (plain itself scores 0 here; the
published 1 of 48 and 0 of 48 hold part of the plain answers out). Makes no model calls.

  python3 -B lab/robust.py
"""
import os, sys, math
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from checks import load
from claims import extract_claims
from run import K, TASKS
from score import envelope, judge, tighter_at
from worlds import WORLDS
batches = "batch1 batch2 batch3 batch4 batch5 batch6 batch7a batch7b batch8 batch9 batch10 batch11 batch12 batch13 batch14 batch15 batch17 batch21 batch22".split()
recs = []
for b in batches:
    try: recs += [dict(r, _b=b) for r in load([b])]
    except Exception as e: print("skip", b, e)
tot = {}; plainwrong = {}
for wn in ["integers", "tictactoe"]:
    world = WORLDS[wn](); target, op = TASKS[wn]
    for model in ["opus", "sonnet"]:
        cell = [r for r in recs if r.get("world") == wn and r["model"] == model and r.get("task", "bound") in ("bound", None)]
        arms = {}
        for r in cell:
            res = (r.get("reply") or {}).get("result")
            if not isinstance(res, str): 
                arms.setdefault(r["condition"], []).append(None); continue
            cl = []
            for t in extract_claims(res, K):
                j, v = judge(t, world, target, op)
                cl.append((j["status"] == "true", v))
            arms.setdefault(r["condition"], []).append(cl)
        plain = [c for c in arms["plain"] if c is not None]
        pw = plainwrong.setdefault(model, [0, 0])
        for c in plain:
            pw[0] += sum(1 for ok, v in c if not ok); pw[1] += len(c)
        penv = envelope([v for c in plain for (ok, v) in c if ok], op)
        fenv = [math.floor(e + 1e-9) for e in penv]
        for a, cs in arms.items():
            t = tot.setdefault((a, model), [0, 0, 0, 0, 0, 0])
            for c in cs:
                if c is None: t[5] += 1; continue
                t[0] += 1
                t[1] += any(ok and tighter_at(v, penv, op) for ok, v in c)
                t[2] += any(ok and tighter_at([math.floor(x + 1e-9) for x in v], fenv, op) for ok, v in c)
                t[3] += sum(1 for ok, v in c if not ok); t[4] += len(c)
arms = sorted({a for a, m in tot})
print("%-26s %-34s %-34s" % ("arm", "opus: original/answers, floored, wrong claims", "sonnet"))
for a in arms:
    row = []
    for m in ("opus", "sonnet"):
        t = tot.get((a, m))
        row.append("-" if not t else "%2d/%-2d fl %2d  wrong %d/%d" % (t[1], t[0], t[2], t[3], t[4]))
    print("%-26s %-34s %-34s" % (a, row[0], row[1]))
print("plain wrong claims:", plainwrong)
