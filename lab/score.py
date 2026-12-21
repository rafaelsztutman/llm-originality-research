"""Score claims: true on every object, and tighter than a reference set somewhere."""
import statistics

from claims import ClaimError, evaluate, parse_claim, parse_rule

REL = 1e-9


def _tol(a, b):
    return REL * max(1.0, abs(a), abs(b))


def target_values(world, target):
    return [float(o[target]) for o in world.objects]


def check_true(values, tvals, op):
    """Return (is_true, number of failing objects, index of the first failure)."""
    bad, first = 0, None
    for i, (v, t) in enumerate(zip(values, tvals)):
        gap = (t - v) if op == "<=" else (v - t)   # positive means the claim fails
        if gap > _tol(v, t):
            bad += 1
            if first is None:
                first = i
    return bad == 0, bad, first


def envelope(vectors, op):
    """Pointwise best bound over a set of true claims."""
    if not vectors:
        return None
    pick = min if op == "<=" else max
    return [pick(col) for col in zip(*vectors)]


def tighter_at(values, env, op):
    """Indices where `values` is strictly tighter than the envelope."""
    if env is None:
        return list(range(len(values)))
    if op == "<=":
        return [i for i, (v, e) in enumerate(zip(values, env)) if v < e - _tol(v, e)]
    return [i for i, (v, e) in enumerate(zip(values, env)) if v > e + _tol(v, e)]


def fingerprint(values):
    """Two claims with the same value on every object are the same claim."""
    return hash(tuple(float(f"{v:.9g}") for v in values))


def judge(text, world, target, op, refs=None):
    """Judge one claim text.

    refs: dict name -> envelope vector (or None). For each, reports where the
    claim is strictly tighter. Returns a dict that can be saved as JSON.
    """
    if getattr(world, "construct", None):   # decision 10: constructions are checked in construct.py
        from construct import SPECS
        return SPECS[world.construct]["judge"](text)
    out = dict(text=text, status=None)
    try:
        if getattr(world, "rule", None):
            claim = parse_rule(text, world.quantities, target)
        else:
            claim = parse_claim(text, target, world.quantities, op)
    except ClaimError as ex:
        out.update(status="unparsable", reason=str(ex))
        return out, None
    out["text"], out["size"] = claim.text, claim.size
    values, undefined = evaluate(claim, world.objects)
    if undefined:
        i, why = undefined
        out.update(status="undefined", reason=why, counterexample=world.objects[i]["label"])
        return out, None
    tvals = target_values(world, target)
    ok, bad, first = check_true(values, tvals, op)
    n = len(tvals)
    if not ok:
        o = world.objects[first]
        out.update(status="false", fail_share=bad / n, counterexample=o["label"],
                   counter_target=o[target], counter_bound=values[first])
        return out, values
    gaps = [abs(v - t) for v, t in zip(values, tvals)]
    out.update(status="true",
               touch_share=sum(1 for g, v, t in zip(gaps, values, tvals) if g <= _tol(v, t)) / n,
               median_gap=statistics.median(gaps),
               fingerprint=fingerprint(values))
    for name, env in (refs or {}).items():
        idx = tighter_at(values, env, op)
        out[f"tighter_{name}"] = len(idx) / n
        if idx:
            best = max(idx, key=lambda i: abs(values[i] - env[i])) if env else idx[0]
            o = world.objects[best]
            out[f"witness_{name}"] = dict(object=o["label"], target=o[target], bound=values[best],
                                          reference=(env[best] if env else None))
    return out, values
