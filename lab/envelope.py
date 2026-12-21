"""Routine search: every small expression, tried mechanically.

Builds all expressions up to three levels over the quantity names and a few
constants, keeps the ones that are true bounds on every object, and returns
their pointwise best (the search envelope). A claim that is strictly tighter
than this envelope somewhere says something that routine search over small
expressions does not.

On a large world the search is screened on a sample of objects first; every
bound that enters the envelope is then verified on the full world. Screening
can miss a bound that only matters off the sample, so on a large world the
envelope is a little weaker than the truly exhaustive one.
"""
import json
import math
import operator
import os
import random
import time
from array import array

from claims import evaluate, parse_claim

CONSTS = ["1", "2", "3", "0.5"]
EPS = 1e-9


def _v_div(a, b):
    if 0.0 in b:
        return None
    return list(map(operator.truediv, a, b))


def _v_pow(a, b):
    if min(a) < 0:
        return None
    try:
        return [x ** y for x, y in zip(a, b)]
    except (OverflowError, ZeroDivisionError):
        return None


BIN = [  # symbol, vector function, commutative, text template
    ("+", lambda a, b: list(map(operator.add, a, b)), True, "{} + {}"),
    ("*", lambda a, b: list(map(operator.mul, a, b)), True, "{} * {}"),
    ("min", lambda a, b: list(map(min, a, b)), True, "min({}, {})"),
    ("max", lambda a, b: list(map(max, a, b)), True, "max({}, {})"),
    ("-", lambda a, b: list(map(operator.sub, a, b)), False, "{} - {}"),
    ("/", _v_div, False, "{} / {}"),
    ("**", _v_pow, False, "{} ** {}"),
]


def _wrap(text, atomic):
    return text if atomic else f"({text})"


def _fmt(tpl, a, b):
    if tpl.startswith(("min", "max")):
        return tpl.format(a[0], b[0])
    return tpl.format(_wrap(a[0], a[2]), _wrap(b[0], b[2]))


def search_envelope(world, target, op, probe_size=3000, seed=0, log=None):
    """Return dict(frontier=[claim texts], seconds=..., tried=..., exact=bool)."""
    t0 = time.time()
    objs = world.objects
    n = len(objs)
    names = [q for q in world.quantities if q != target]
    exact = not probe_size or probe_size >= n
    if exact:
        idx = list(range(n))
    else:
        rng = random.Random(seed)
        head = list(range(min(300, n)))
        idx = sorted(set(head) | set(rng.sample(range(n), probe_size - len(head))))
    T = [float(objs[i][target]) for i in idx]
    Tfull = [float(o[target]) for o in objs]
    sign = 1.0 if op == "<=" else -1.0   # work with gaps: sign * (bound - target) >= 0

    def is_true(vec, tv):
        return min(map(lambda v, t: sign * (v - t), vec, tv)) >= -EPS

    env_p = None      # envelope on the screening sample
    kept = []         # (text, full vector as array) for every verified bound that improved the envelope
    tried = 0

    def consider(text, vec):
        nonlocal env_p, tried
        tried += 1
        if not is_true(vec, T):
            return
        if env_p is not None:
            better = min(map(lambda v, e: sign * (v - e), vec, env_p)) < -EPS
            if not better:
                return
        if exact:
            full = vec
        else:
            claim = parse_claim(f"{target} {op} {text}", target, world.quantities, op)
            full, undefined = evaluate(claim, objs)
            if undefined or not is_true(full, Tfull):
                return
        kept.append((text, array("d", full)))
        pick = min if op == "<=" else max
        env_p = list(vec) if env_p is None else list(map(pick, env_p, vec))

    # level 1: names, constants, sqrt and log2 of names   -> (text, vector, atomic)
    leaves = [(q, [float(objs[i][q]) for i in idx], True) for q in names]
    leaves += [(c, [float(c)] * len(idx), True) for c in CONSTS]
    level1 = list(leaves)
    for q, vec, _ in leaves[:len(names)]:
        if min(vec) >= 0:
            level1.append((f"sqrt({q})", [math.sqrt(x) for x in vec], True))
        if min(vec) > 0:
            level1.append((f"log2({q})", [math.log2(x) for x in vec], True))
    seen = set()
    for item in level1:
        seen.add(hash(tuple(item[1])))
        consider(item[0], item[1])

    # level 2: level1 op level1
    level2 = []
    for i, a in enumerate(level1):
        for j, b in enumerate(level1):
            for sym, fn, comm, tpl in BIN:
                if comm and j < i:
                    continue
                vec = fn(a[1], b[1])
                if vec is None:
                    continue
                h = hash(tuple(vec))
                if h in seen:
                    continue
                seen.add(h)
                item = (_fmt(tpl, a, b), vec, False)
                level2.append(item)
                consider(item[0], vec)
    if log:
        log(f"  level 2: {len(level2)} distinct expressions, {time.time() - t0:.0f}s")

    # level 3: level2 op leaf, leaf op level2
    for a in level2:
        for b in leaves:
            for sym, fn, comm, tpl in BIN:
                vec = fn(a[1], b[1])
                if vec is not None:
                    consider(_fmt(tpl, a, b), vec)
                if not comm:
                    vec = fn(b[1], a[1])
                    if vec is not None:
                        consider(_fmt(tpl, b, a), vec)

    # frontier: verified bounds that are the best somewhere on the full world
    pick = min if op == "<=" else max
    env = [pick(col) for col in zip(*[v for _, v in kept])] if kept else None
    frontier = []
    for text, vec in kept:
        if any(abs(v - e) <= EPS * max(1.0, abs(e)) for v, e in zip(vec, env)):
            frontier.append(text)
    return dict(world=world.name, target=target, op=op, exact=exact, tried=tried,
                seconds=round(time.time() - t0, 1), frontier=frontier)


def cached_envelope(world, target, op, cache_dir, log=None):
    """Envelope vector and frontier texts, computed once and stored as claim texts."""
    os.makedirs(cache_dir, exist_ok=True)
    path = os.path.join(cache_dir, f"envelope_{world.name}_{target}_{'ub' if op == '<=' else 'lb'}.json")
    if os.path.exists(path):
        res = json.load(open(path))
    else:
        res = search_envelope(world, target, op, log=log)
        json.dump(res, open(path, "w"), indent=1)
    vectors = []
    for text in res["frontier"]:
        claim = parse_claim(f"{target} {op} {text}", target, world.quantities, op)
        vec, undefined = evaluate(claim, world.objects)
        assert not undefined, text
        vectors.append(vec)
    pick = min if op == "<=" else max
    env = [pick(col) for col in zip(*vectors)] if vectors else None
    return env, res
