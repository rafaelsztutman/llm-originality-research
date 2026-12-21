"""Parse and evaluate claims of the form `target <= EXPR` or `target >= EXPR`.

Model output is never run as code. The expression is parsed to a syntax tree,
every node is checked against a short allow-list, and the tree is turned into
plain Python closures.
"""
import ast
import math
import re
from dataclasses import dataclass

MAX_SYMBOLS = 25


class ClaimError(Exception):
    """The text is not a well-formed claim."""


class Undefined(Exception):
    """The expression has no value on some object."""


def _div(a, b):
    if b == 0:
        raise Undefined("division by zero")
    return a / b


def _pow(a, b):
    try:
        r = float(a) ** float(b)
    except ZeroDivisionError:
        raise Undefined("zero to a negative power")
    except OverflowError:
        return math.inf
    if isinstance(r, complex):
        raise Undefined("negative base with a fractional power")
    return r


def _sqrt(x):
    if x < 0:
        raise Undefined("square root of a negative number")
    return math.sqrt(x)


def _log2(x):
    if x <= 0:
        raise Undefined("log2 of a non-positive number")
    return math.log2(x)


def _log(x):
    if x <= 0:
        raise Undefined("log of a non-positive number")
    return math.log(x)


def _floor(x):
    if math.isinf(x):
        return x
    return float(math.floor(x))


def _ceil(x):
    if math.isinf(x):
        return x
    return float(math.ceil(x))


BINOPS = {
    ast.Add: lambda a, b: a + b,
    ast.Sub: lambda a, b: a - b,
    ast.Mult: lambda a, b: a * b,
    ast.Div: _div,
    ast.Pow: _pow,
    ast.BitXor: _pow,   # models often write ^ for a power
}
FUNCS = {  # name -> (function, minimum arguments, maximum arguments)
    "min": (min, 2, 8), "max": (max, 2, 8),
    "sqrt": (_sqrt, 1, 1), "log2": (_log2, 1, 1), "log": (_log, 1, 1),
    "floor": (_floor, 1, 1), "ceil": (_ceil, 1, 1), "abs": (abs, 1, 1),
}


CMPOPS = {
    ast.Lt: lambda a, b: a < b, ast.LtE: lambda a, b: a <= b, ast.Gt: lambda a, b: a > b,
    ast.GtE: lambda a, b: a >= b, ast.Eq: lambda a, b: a == b, ast.NotEq: lambda a, b: a != b,
}


def _compile(node, names, logic=False):
    """Return (function of one object, number of symbols). `logic` allows comparisons and and/or/not
    (rule worlds only); they give 1.0 for true and 0.0 for false."""
    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
            raise ClaimError("only plain numbers are allowed as constants")
        v = float(node.value)
        return (lambda o: v), 1
    if isinstance(node, ast.Name):
        if node.id not in names:
            raise ClaimError(f"`{node.id}` is not an allowed quantity")
        k = node.id
        return (lambda o: o[k]), 1
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        f, s = _compile(node.operand, names, logic)
        if isinstance(node.op, ast.USub):
            return (lambda o: -f(o)), s + 1
        return f, s + 1
    if isinstance(node, ast.BinOp) and type(node.op) in BINOPS:
        op = BINOPS[type(node.op)]
        left, sl = _compile(node.left, names, logic)
        right, sr = _compile(node.right, names, logic)
        return (lambda o: op(left(o), right(o))), sl + sr + 1
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and not node.keywords:
        if node.func.id not in FUNCS:
            raise ClaimError(f"function `{node.func.id}` is not allowed")
        fn, lo, hi = FUNCS[node.func.id]
        if not lo <= len(node.args) <= hi:
            raise ClaimError(f"`{node.func.id}` takes {lo} to {hi} arguments")
        parts = [_compile(a, names, logic) for a in node.args]
        fs = [p[0] for p in parts]
        size = 1 + sum(p[1] for p in parts)
        if len(fs) == 1:
            f0 = fs[0]
            return (lambda o: fn(f0(o))), size
        return (lambda o: fn(*[f(o) for f in fs])), size
    if logic and isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
        f, s = _compile(node.operand, names, logic)
        return (lambda o: 0.0 if f(o) else 1.0), s + 1
    if logic and isinstance(node, ast.BoolOp):
        parts = [_compile(v, names, logic) for v in node.values]
        fs = [p[0] for p in parts]
        size = len(fs) - 1 + sum(p[1] for p in parts)
        if isinstance(node.op, ast.And):
            return (lambda o: 1.0 if all(f(o) for f in fs) else 0.0), size
        return (lambda o: 1.0 if any(f(o) for f in fs) else 0.0), size
    if logic and isinstance(node, ast.Compare) and all(type(op) in CMPOPS for op in node.ops):
        parts = [_compile(v, names, logic) for v in [node.left] + node.comparators]
        fs = [p[0] for p in parts]
        ops = [CMPOPS[type(op)] for op in node.ops]
        size = len(ops) + sum(p[1] for p in parts)

        def cmp(o):
            vals = [f(o) for f in fs]
            return 1.0 if all(op(a, b) for op, a, b in zip(ops, vals, vals[1:])) else 0.0
        return cmp, size
    raise ClaimError(f"`{type(node).__name__}` is not allowed in a claim")


@dataclass
class Claim:
    text: str       # normalised `target <= expr`
    target: str
    op: str         # '<=' or '>='
    rhs: str
    fn: object
    size: int


_SUBS = {"≤": "<=", "≥": ">=", "×": "*", "·": "*", "−": "-", "–": "-", "÷": "/"}


def normalise(text):
    for a, b in _SUBS.items():
        text = text.replace(a, b)
    text = text.strip().strip("`$").strip()
    text = text.replace("\\le ", "<= ").replace("\\ge ", ">= ")
    return text.rstrip(".;, ").strip("`$").strip()


def parse_claim(text, target, quantities, op=None):
    """Parse one claim. `quantities` is the full vocabulary; the target may not appear on the right."""
    t = normalise(text)
    m = re.match(r"^([A-Za-z_]\w*)\s*(<=|>=)\s*(.+)$", t, re.S)
    if not m:
        raise ClaimError("not of the form `target <= expression` or `target >= expression`")
    name, sign, rhs = m.group(1), m.group(2), m.group(3).strip()
    if name != target:
        raise ClaimError(f"the left side must be `{target}`")
    if op and sign != op:
        raise ClaimError(f"the bound must use `{op}`")
    try:
        tree = ast.parse(rhs, mode="eval")
    except SyntaxError:
        raise ClaimError("the expression does not parse")
    names = set(quantities) - {target}
    if target in {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}:
        raise ClaimError(f"`{target}` may not appear in its own bound")
    fn, size = _compile(tree.body, names)
    if size > MAX_SYMBOLS:
        raise ClaimError(f"the expression uses {size} symbols; the cap is {MAX_SYMBOLS}")
    return Claim(text=f"{target} {sign} {rhs}", target=target, op=sign, rhs=rhs, fn=fn, size=size)


def parse_rule(text, quantities, target="miss"):
    """Parse `IF CONDITION` (rule worlds). The claim's value is 0 where the condition holds and 1
    elsewhere, so `miss <= value` is true exactly when every covered object has the property,
    and a claim is tighter than another where it covers an object the other does not."""
    t = normalise(text)
    t = re.sub(r"\s+THEN\b.*$", "", t, flags=re.S | re.I).strip()
    m = re.match(r"^(?:IF|WHEN)\b\s*(.+)$", t, re.S | re.I)
    cond = (m.group(1) if m else t).strip()   # the claim line may give the bare condition.replace("&&", " and ").replace("||", " or ")
    try:
        tree = ast.parse(cond, mode="eval")
    except SyntaxError:
        raise ClaimError("the condition does not parse")
    fn, size = _compile(tree.body, set(quantities) - {target}, logic=True)
    if size > MAX_SYMBOLS:
        raise ClaimError(f"the condition uses {size} symbols; the cap is {MAX_SYMBOLS}")
    return Claim(text=f"IF {cond}", target=target, op="<=", rhs=cond,
                 fn=lambda o: 0.0 if fn(o) else 1.0, size=size)


def evaluate(claim, objects):
    """Value of the right-hand side on every object.

    Returns (values, None), or (None, (index, reason)) if it is undefined somewhere.
    """
    out = []
    fn = claim.fn
    for i, o in enumerate(objects):
        try:
            v = fn(o)
        except Undefined as ex:
            return None, (i, str(ex))
        except (OverflowError, ValueError, ZeroDivisionError) as ex:
            return None, (i, type(ex).__name__)
        if isinstance(v, complex) or v != v:
            return None, (i, "not a real number")
        out.append(float(v))
    return out, None


def extract_claims(reply, k):
    """The last k lines of a reply that start with CLAIM:."""
    found = []
    for line in reply.splitlines():
        # Markdown bold around the label is tolerated; `**` inside the bound is the power operator.
        m = re.match(r"^[\s>*\-`]*CLAIM\s*:[\s*]*(.+?)\s*$", line)
        if m:
            found.append(m.group(1))
    return found[-k:]
