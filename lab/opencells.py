"""Open requests (batches 18 and 19): overlap per request-and-model cell, sign tests over the 10 cells
(5 requests on 2 models, so the cells are not fully independent), and repetition between replies.
Overlap uses rule c (half the content words in common). Makes no model calls.

  python3 -B lab/opencells.py
"""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import openlist as O
from math import comb
recs = {}
for b in ("pilot18","batch18","pilot19","batch19","batch21a"):
    recs.update(O.load(b))
cell = {}
items_by = {}
for r in recs.values():
    q, m = r["req"], r["model"]
    if r["arm"] == "draft":
        continue
    pool_recs = [x for x in recs.values() if x["req"]==q and x["model"]==m and x["arm"]=="plain" and x["sample"]>=3]
    items = O.reply_items(r)
    pool = [p for x in pool_recs if x["id"]!=r["id"] for p in O.parse_items(x["reply"]["result"])]
    arm = r["arm"] if r["arm"]!="plain" else ("plain_chance" if r["sample"]<3 else "plain_pool")
    if not items:   # a reply with no items in the asked format is left out
        continue
    cell.setdefault((arm,q,m), []).append(O.share_in_pool(items, pool, O.same_c))
    items_by.setdefault((arm,q,m), []).append(items)
arms = ["plain_chance","plain_pool","keep","beat","critic","critic_chain","beat_chain","exclude","critic_written"]
if any(a == "unusual" for a, q, m in cell):   # batch 21a
    arms += ["unusual", "beat_sep"]
mean = lambda xs: sum(xs)/len(xs)
print("cell means (rule c)")
for q in O.REQUESTS:
    for m in O.MODELS:
        print(q, m, " ".join(f"{a}:{mean(cell[(a,q,m)]):.2f}(n{len(cell[(a,q,m)])})" for a in arms))
def sign(a, b):
    lo = hi = tie = 0
    for q in O.REQUESTS:
        for m in O.MODELS:
            x, y = mean(cell[(a,q,m)]), mean(cell[(b,q,m)])
            if abs(x-y) < 1e-12: tie += 1
            elif x < y: lo += 1
            else: hi += 1
    n = lo + hi
    one = sum(comb(n,k) for k in range(lo, n+1))/2**n
    two = min(1.0, 2*min(sum(comb(n,k) for k in range(lo, n+1)), sum(comb(n,k) for k in range(0, lo+1)))/2**n)
    return f"{a} lower than {b} in {lo}, higher in {hi}, ties {tie}; one-sided p={one:.3f}, two-sided p={two:.3f}"
for a,b in (("critic","keep"),("critic","plain_chance"),("critic","beat"),("exclude","beat"),("critic_written","critic"),("critic_chain","critic"),("beat_chain","beat"),("beat","plain_chance"),("keep","plain_chance"),("critic","unusual"),("unusual","plain_chance"),("unusual","keep"),("beat_sep","plain_chance"),("beat_sep","beat"),("beat_sep","critic")):
    if any(x not in arms for x in (a, b)):
        continue
    print(sign(a,b))
# request-level sign test (5 requests, averaging both models)
def sign_req(a,b):
    lo=0
    for q in O.REQUESTS:
        x = mean([mean(cell[(a,q,m)]) for m in O.MODELS]); y = mean([mean(cell[(b,q,m)]) for m in O.MODELS])
        lo += x < y
    return f"{a} < {b} in {lo} of 5 requests"
print(sign_req("critic","keep"), sign_req("critic","beat"), sign_req("exclude","beat"))
# repetition: share of items also appearing in another reply of same arm (rule c), mean over requests
def rep(a, m, rule=O.same_c):
    vals = []
    for q in O.REQUESTS:
        reps = items_by[(a,q,m)]
        tot = hit = 0
        for i, its in enumerate(reps):
            others = [O.tokens(p) for j, o in enumerate(reps) if j != i for p in o]
            for it in its:
                tot += 1
                t = O.tokens(it)
                hit += any(rule(t, o) for o in others)
        vals.append(hit/max(tot,1))
    return mean(vals)
for a in arms:
    print(a, "repetition S/O:", f"{rep(a,'sonnet'):.0%} / {rep(a,'opus'):.0%}")
