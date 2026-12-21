"""Runs one model-written function against test calls, in a separate process.

Not imported by the engine: engine/puzzles.py starts it with `python -I -S`,
sends {"code", "ban", "calls"} as JSON on stdin and reads JSON from stdout.

The code comes from a language model, so it is treated as untrusted: imports
are limited to a few standard modules, file and process access is not
available, and every call has a time limit. This is a guard against accidents,
not a security boundary.
"""
import ast
import json
import re
import resource
import signal
import sys

MODULES = {
    "math", "cmath", "operator", "functools", "itertools", "collections", "heapq", "bisect",
    "string", "fractions", "decimal", "statistics", "numbers", "array", "struct", "re",
}
NO_NAMES = {
    "open", "exec", "eval", "compile", "__import__", "input", "breakpoint", "globals", "locals",
    "vars", "getattr", "setattr", "delattr", "exit", "quit", "help", "memoryview", "__builtins__",
}
# double-underscore methods a puzzle answer may reasonably call, e.g. a.__add__(b)
DUNDER = re.compile(
    r"__(r|i)?(add|sub|mul|matmul|truediv|floordiv|mod|divmod|pow|lshift|rshift|and|or|xor|neg|pos|abs|"
    r"invert|eq|ne|lt|le|gt|ge|getitem|len|contains|index|int|float|bool|str|repr|iter|next|call|hash)__$"
)
ORDER = (ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.Eq, ast.NotEq)  # membership and identity tests are not banned


def unsafe(tree) -> str | None:
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            bad = [a.name for a in node.names if a.name.split(".")[0] not in MODULES]
            if bad:
                return f"import {bad[0]}"
        elif isinstance(node, ast.ImportFrom):
            if (node.module or "").split(".")[0] not in MODULES:
                return f"import {node.module}"
        elif isinstance(node, ast.Name) and node.id in NO_NAMES:
            return node.id
        elif isinstance(node, ast.Attribute) and node.attr.startswith("__") and not DUNDER.match(node.attr):
            return node.attr
    return None


def broken_rules(tree, ban: dict) -> list[str]:
    ops, nodes = set(ban.get("ops", [])), set(ban.get("nodes", []))
    names, attrs = set(ban.get("names", [])), set(ban.get("attrs", []))
    found = []
    for node in ast.walk(tree):
        kind = type(node).__name__
        if isinstance(node, (ast.BinOp, ast.UnaryOp, ast.AugAssign)) and type(node.op).__name__ in ops:
            found.append(type(node.op).__name__)
        if kind == "Compare":
            if "Compare" in nodes and any(isinstance(o, ORDER) for o in node.ops):
                found.append("Compare")
        elif kind in nodes:
            found.append(kind)
        if isinstance(node, ast.Name) and node.id in names:
            found.append(node.id)
        if isinstance(node, ast.Attribute) and (node.attr in attrs or node.attr in names):
            found.append(node.attr)
    return sorted(set(found))


def safe_builtins() -> dict:
    import builtins

    keep = (
        "abs all any ascii bin bool bytearray bytes callable chr complex dict divmod enumerate filter float "
        "format frozenset hash hex int isinstance issubclass iter len list map max min next object oct ord "
        "pow range repr reversed round set slice sorted str sum tuple type zip True False None "
        "Exception ValueError TypeError ZeroDivisionError IndexError KeyError StopIteration RecursionError "
        "OverflowError ArithmeticError AssertionError __build_class__"
    ).split()
    out = {k: getattr(builtins, k) for k in keep}
    real_import = builtins.__import__

    def limited_import(name, *args, **kwargs):
        if name.split(".")[0] not in MODULES:
            raise ImportError(name)
        return real_import(name, *args, **kwargs)

    out["__import__"] = limited_import
    out["print"] = lambda *a, **k: None
    return out


def encode(v) -> dict:
    if isinstance(v, bool):
        return {"t": "bool", "v": v}
    if isinstance(v, int):
        return {"t": "int", "v": str(v)}
    if isinstance(v, float):
        return {"t": "float", "v": repr(v)}
    if isinstance(v, str):
        return {"t": "str", "v": v}
    return {"t": "other", "v": repr(v)[:600]}


def on_alarm(signum, frame):
    raise TimeoutError()


def main() -> None:
    job = json.load(sys.stdin)
    try:
        tree = ast.parse(job["code"])
    except SyntaxError as e:
        print(json.dumps({"status": "syntax", "detail": str(e)[:100]}))
        return
    rules = broken_rules(tree, job.get("ban", {}))  # the puzzle's own rules are reported first
    if rules:
        print(json.dumps({"status": "banned", "detail": ", ".join(rules)}))
        return
    bad = unsafe(tree)
    if bad:
        print(json.dumps({"status": "unsafe", "detail": bad}))
        return

    resource.setrlimit(resource.RLIMIT_CPU, (20, 20))
    sys.setrecursionlimit(20000)
    signal.signal(signal.SIGALRM, on_alarm)
    env = {"__builtins__": safe_builtins(), "__name__": "answer"}
    results = []
    try:
        signal.setitimer(signal.ITIMER_REAL, 2.0)
        exec(compile(tree, "answer", "exec"), env)
        signal.setitimer(signal.ITIMER_REAL, 0)
        fn = env.get("f")
        if not callable(fn):
            defs = [n.name for n in tree.body if isinstance(n, ast.FunctionDef)]
            fn = env.get(defs[-1]) if defs else None
        if not callable(fn):
            print(json.dumps({"status": "no_function", "detail": ""}))
            return
        for args in job["calls"]:
            signal.setitimer(signal.ITIMER_REAL, 1.0)
            results.append(encode(fn(*args)))
            signal.setitimer(signal.ITIMER_REAL, 0)
    except BaseException as e:  # includes the time limit and recursion overflow
        signal.setitimer(signal.ITIMER_REAL, 0)
        print(json.dumps({"status": "error", "detail": type(e).__name__, "results": results}))
        return
    print(json.dumps({"status": "ran", "results": results}))


if __name__ == "__main__":
    main()
