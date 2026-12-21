"""Open requests: does each reply keep to the limits the request states? Makes no model calls.

Each request asks for a set number of items, each within a word limit. For every arm and model this prints the
share of replies with the right number of items, with every item within the word limit, and with both.
This is the part of "fit" a program can check; whether the answers are good is not measured.

  python3 -B lab/openfit.py
"""
import collections, sys
sys.dont_write_bytecode = True
import openlist as O

recs = {}
for b in ("pilot18", "batch18", "pilot19", "batch19", "batch21a"):
    recs.update(O.load(b))
res = collections.defaultdict(lambda: [0, 0, 0, 0])
for r in recs.values():
    arm = "plain" if r["arm"] == "draft" else r["arm"]
    q, items = O.REQUESTS[r["req"]], O.reply_items(r)
    okn = len(items) == q["n"]
    okw = bool(items) and all(len(i.split()) <= q["words"] for i in items)
    k = res[(arm, r["model"])]
    k[0] += 1; k[1] += okn; k[2] += okw; k[3] += okn and okw
print("arm, model: replies | right number of items | every item within the word limit | both")
for arm in ("plain", "unusual", "critic", "beat", "beat_sep", "keep", "exclude", "critic_chain", "beat_chain", "critic_written"):
    for m in O.MODELS:
        n, x, y, z = res[(arm, m)]
        if n:
            print(f"{arm:15s} {m:6s} {n:4d} | {x / n:4.0%} | {y / n:4.0%} | {z / n:4.0%}")
