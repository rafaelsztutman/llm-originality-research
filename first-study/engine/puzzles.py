"""Puzzle track: answers are checked by a program, not by a judge.

    uv run python -m engine.puzzles --selftest
    uv run python -m engine.puzzles data/runs/puzzles1.jsonl

For a run file it writes <run>.checked.jsonl with, per answer:
    valid       the answer follows the puzzle's rules and is correct
    detail      ok, or why it failed (banned, wrong, error, syntax, no_answer, not_a_word, ...)
    answer      the extracted code, expression, word, number or arrangement
    family      for valid answers: the approach (code puzzles) or the answer itself
    score       for optimisation puzzles: the answer's score
    nondefault  valid and different from what plain answers usually give
                (for optimisation puzzles: better than the middle plain answer)
    beyond      valid and not on the puzzle's list of known answers or approaches
                (for optimisation puzzles: as good as the best score known)
and <run>.puzzles.md with these rates per puzzle type and mechanism. A rate that
does not apply to a puzzle (no list of known answers, or every valid answer is
already known) is left out of the average.

Validity is decided by code. Sorting a valid code answer into an approach is
done by a model, so "beyond known" for code puzzles should be read by a person
before it is relied on; everywhere else it is an exact match.
"""
from __future__ import annotations

import argparse
import ast
import itertools
import json
import math
import re
import statistics
import subprocess
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

import yaml

from .models import get_client
from .run import load_rows

ROOT = Path(__file__).resolve().parent.parent
RUNNER = Path(__file__).with_name("puzzle_runner.py")
WORDS = Path("/usr/share/dict/words")
CLASSIFIER = "ollama:qwen3.6:35b-a3b"


@lru_cache
def specs() -> dict:
    return {p["id"]: p for p in yaml.safe_load((ROOT / "puzzles.yaml").read_text())["puzzles"]}


# ---------------------------------------------------------------- code puzzles

# name: (calls, reference function, how results are compared)
TESTS = {
    "is_even": (
        [[n] for n in (0, 1, 2, 3, -1, -2, -3, 10, 11, -10, -11, 255, 256, -255, -256, 1001, -1001, 4096, -4097, 9998, 9999)],
        lambda n: n % 2 == 0, "bool",
    ),
    "add": (
        [[0, 0], [1, 2], [5, 7], [-1, 1], [-5, -7], [-5, 3], [5, -3], [100, -100], [123, 456], [-123, 456],
         [123, -456], [-999, -1], [1000, 1000], [-1000, 999], [0, -17], [37, 0], [65535, 1], [-65536, 65535]],
        lambda a, b: a + b, "int",
    ),
    "maximum": (
        [[1, 2], [2, 1], [0, 0], [-1, 1], [1, -1], [-5, -7], [-7, -5], [100, 100], [-3, -3], [999, 1000],
         [1000, 999], [0, -1], [-1, 0], [123456, -123456], [-123456, 123456]],
        lambda a, b: max(a, b), "int",
    ),
    "reverse": (
        [[s] for s in ("", "a", "ab", "abc", "hello", "racecar", "Hello, World!", "  spaces  ", "àéî", "ab" * 50, "xyz" * 100)],
        lambda s: s[::-1], "str",
    ),
    "multiply": (
        [[0, 0], [0, 5], [5, 0], [1, 1], [2, 3], [-2, 3], [2, -3], [-2, -3], [7, 8], [12, -12], [-15, 15],
         [100, 100], [-100, 37], [37, -100], [999, 999], [-999, 2], [1, -1], [250, 4], [1000, 1000]],
        lambda a, b: a * b, "int",
    ),
    "absolute": (
        [[n] for n in (0, 1, -1, 5, -5, 17, -17, 100, -100, 999, -999, 123456, -123456, 10**6, -(10**6))],
        lambda n: abs(n), "strict_int",
    ),
    "primes": ([[]], lambda: [n for n in range(2, 100) if all(n % i for i in range(2, n))], "repr"),
}


def extract_code(text: str) -> str | None:
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", text, flags=re.S)
    # A reply can hold a first attempt, "wait, that uses slicing", and a corrected
    # version. The answer is the last block that defines f, not the first.
    for want in (r"def f\(|^f\s*=\s*lambda", r"def |lambda"):
        for b in reversed(blocks):
            if re.search(want, b, flags=re.M):
                return b.strip()
    if blocks:
        return blocks[-1].strip()
    i = text.find("def ")
    if i < 0:
        m = re.search(r"^f\s*=\s*lambda.*$", text, flags=re.M)
        return m.group(0) if m else None
    j = text.rfind("\nimport ", 0, i)
    k = text.rfind("\nfrom ", 0, i)
    start = min([x + 1 for x in (j, k) if x >= 0] or [i])
    if text.startswith(("import ", "from ")):
        start = 0
    return text[start:].strip()


def matches(result: dict, expected, mode: str) -> bool:
    t, v = result["t"], result["v"]
    if mode == "repr":
        return t == "other" and v == repr(expected)
    if mode == "bool":
        return t in ("bool", "int") and bool(int(v) if t == "int" else v) == expected
    if mode == "str":
        return t == "str" and v == expected
    if t == "int":
        return int(v) == expected
    if t == "float" and mode == "int":  # an exact whole float is accepted where the rules do not ask for an int
        f = float(v)
        return f == f and abs(f) != float("inf") and f.is_integer() and int(f) == expected
    return False


def check_code(spec: dict, text: str) -> dict:
    code = extract_code(text)
    if not code:
        return {"valid": False, "detail": "no_answer", "answer": None}
    calls, ref, mode = TESTS[spec["tests"]]
    job = json.dumps({"code": code, "ban": spec.get("ban", {}), "calls": calls})
    try:
        p = subprocess.run([sys.executable, "-I", "-S", str(RUNNER)], input=job, capture_output=True, text=True, timeout=40)
        out = json.loads(p.stdout) if p.stdout.strip() else {"status": "error", "detail": "crashed"}
    except subprocess.TimeoutExpired:
        out = {"status": "error", "detail": "TimeoutError"}
    if out["status"] != "ran":
        detail = out["status"] + (f": {out['detail']}" if out.get("detail") else "")
        return {"valid": False, "detail": detail, "answer": code}
    ok = all(matches(r, ref(*args), mode) for r, args in zip(out["results"], calls))
    res = {"valid": ok, "detail": "ok" if ok else "wrong", "answer": code}
    if ok and spec.get("score") == "length":
        res["score"] = len(code.strip())
        res["family"] = str(res["score"])
    return res


CLASSIFY = """A Python function was written as an answer to this puzzle.

Puzzle: {prompt}

The function:
{code}

Known approaches:
{families}
- other: none of the above

Which approach does the function mainly use? Give a reason of at most 20 words, then the id of the approach."""


def classify(client, spec: dict, code: str) -> dict:
    fams = spec["families"]
    schema = {
        "type": "object",
        "properties": {"reason": {"type": "string"}, "family": {"type": "string", "enum": [*fams, "other"]}},
        "required": ["reason", "family"],
    }
    raw = client.generate(
        CLASSIFY.format(prompt=spec["prompt"], code=code, families="\n".join(f"- {k}: {v}" for k, v in fams.items())),
        seed=0, temperature=0.0, max_tokens=120, schema=schema,
    )
    d = json.loads(raw)
    fam = d.get("family") if d.get("family") in fams else "other"
    return {"family": fam, "family_reason": d.get("reason", "")}


# ---------------------------------------------------------------- expression puzzles

def last_line(text: str) -> str:
    text = re.sub(r"```\w*", "", text).replace("`", "")
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    line = lines[-1] if lines else ""
    bold = re.fullmatch(r"\*\*(.*?)\*\*\.?", line)  # markdown bold around the whole answer
    return bold.group(1) if bold else line


def evaluate(node) -> Fraction:
    if isinstance(node, ast.Expression):
        return evaluate(node.body)
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return Fraction(node.value)
    if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
        a, b = evaluate(node.left), evaluate(node.right)
        if isinstance(node.op, ast.Add):
            return a + b
        if isinstance(node.op, ast.Sub):
            return a - b
        if isinstance(node.op, ast.Mult):
            return a * b
        return a / b
    raise ValueError("not allowed")


def check_expr_line(spec: dict, line: str) -> dict:
    line = re.sub(r"=\s*-?\d+\s*\.?\s*\$*$", "", line)
    # the longest run of expression characters, so "The answer is 6/(1-3/4)." still counts
    runs = re.findall(r"[0-9(][0-9+\-*/()\s]*[0-9)]", line)
    e = re.sub(r"\s+", "", max(runs, key=len)) if runs else ""
    if not e or not re.search(r"[+\-*/]", e) or "**" in e or "//" in e:
        return {"valid": False, "detail": "no_answer", "answer": e or None}
    try:
        tree = ast.parse(e, mode="eval")
        value = evaluate(tree)
    except (SyntaxError, ValueError, ZeroDivisionError):
        return {"valid": False, "detail": "syntax", "answer": e}
    answer = ast.unparse(tree).replace(" ", "")  # one spelling per expression: no spaces, no spare brackets
    c = spec["check"]
    numbers = [n.value for n in ast.walk(tree) if isinstance(n, ast.Constant)]
    if c["type"] == "ordered_digits" and re.sub(r"\D", "", e) != c["digits"]:
        return {"valid": False, "detail": "banned: digits", "answer": answer}
    if c["type"] == "use_each" and sorted(numbers) != sorted(c["numbers"]):
        return {"valid": False, "detail": "banned: numbers", "answer": answer}
    ok = value == c["target"]
    return {"valid": ok, "detail": "ok" if ok else "wrong", "answer": answer, "family": answer if ok else None}


def check_expr(spec: dict, text: str) -> dict:
    """Valid if any line of the reply is a valid expression; otherwise the first line that
    holds an expression is reported, so a note added after the answer does not hide it."""
    raw = text.replace("×", "*").replace("÷", "/").replace("−", "-").replace("–", "-").replace("\\", "")
    raw = re.sub(r"```\w*", "", raw).replace("`", "")
    lines = [re.sub(r"\*\*(.+?)\*\*", r"\1", ln.strip()) for ln in raw.splitlines() if ln.strip()]
    results = [check_expr_line(spec, ln) for ln in lines]
    for r in results:
        if r["valid"]:
            return r
    for r in results:
        if r["detail"] != "no_answer":
            return r
    return {"valid": False, "detail": "no_answer", "answer": None}


# ---------------------------------------------------------------- word puzzles

@lru_cache
def dictionary() -> frozenset:
    return frozenset(w.strip().lower() for w in WORDS.read_text().splitlines())


def is_word(w: str) -> bool:
    """The system word list has no plurals or verb forms, so common endings are tried too."""
    d = dictionary()
    return w in d or any(w.endswith(s) and w[: -len(s)] in d for s in ("s", "es", "d", "ed", "ing", "ly"))


def check_word(spec: dict, text: str) -> dict:
    bold = re.findall(r"\*\*([A-Za-z]+)\*\*", text)
    tokens = bold[-1:] or re.findall(r"[A-Za-z]+", last_line(text))
    if not tokens:
        return {"valid": False, "detail": "no_answer", "answer": None}
    w = tokens[-1].lower()  # "The word is facetious." still counts
    c = spec["check"]
    if c["type"] == "link":
        d = dictionary()
        ok = w not in c["cues"] and len(w) > 1 and all(cue + w in d or w + cue in d for cue in c["cues"])
        return {"valid": ok, "detail": "ok" if ok else "wrong", "answer": w, "family": w if ok else None}
    if c["type"] == "vowels_in_order":
        fits = [ch for ch in w if ch in "aeiou"] == list("aeiou")
    else:
        fits = set(w) <= set(c["letters"]) and len(w) >= c["min_length"]
    if not fits:
        return {"valid": False, "detail": "wrong", "answer": w}
    if not is_word(w):
        return {"valid": False, "detail": "not_a_word", "answer": w}
    return {"valid": True, "detail": "ok", "answer": w, "family": w}


# ---------------------------------------------------------------- numbers, lists, grids, points

def plain(text: str) -> str:
    return re.sub(r"```\w*", "", text).replace("`", "").replace("**", "")


def ints(text: str) -> list[int]:
    return [int(x) for x in re.findall(r"-?\d+", text)]


def check_number(spec: dict, text: str) -> dict:
    bold = re.findall(r"\*\*\s*(-?[\d,]*\d)", text)
    line = bold[-1] if bold else last_line(text)
    found = re.findall(r"-?\d+", re.sub(r"(?<=\d),(?=\d{3}\b)", "", line))
    if not found:
        return {"valid": False, "detail": "no_answer", "answer": None}
    n = int(found[-1])
    c = spec["check"]
    if c["type"] == "equals":
        ok = n == c["target"]
    elif c["type"] == "digit_cubes":
        ok = n > 1 and sum(int(d) ** 3 for d in str(n)) == n
    else:  # reversible_square
        rev = int(str(n)[::-1]) if n > 0 else 0
        ok = n > 100 and n % 10 != 0 and rev != n and math.isqrt(n) ** 2 == n and math.isqrt(rev) ** 2 == rev
    return {"valid": ok, "detail": "ok" if ok else "wrong", "answer": str(n), "family": str(n) if ok else None}


def take(text: str, count: int) -> list[int] | None:
    """The whole numbers of the answer: the last line if it has the right count, else the whole reply."""
    for part in (last_line(text), plain(text)):
        found = ints(part)
        if len(found) == count:
            return found
    return None


def check_list(spec: dict, text: str) -> dict:
    c = spec["check"]
    v = take(text, c["n"])
    if v is None:
        return {"valid": False, "detail": "no_answer", "answer": None}
    answer = " ".join(map(str, v))
    if c["type"] == "queens":
        n = c["n"]
        ok = sorted(v) == list(range(1, n + 1)) and all(abs(v[i] - v[j]) != j - i for i in range(n) for j in range(i + 1, n))
        return {"valid": ok, "detail": "ok" if ok else "wrong", "answer": answer, "family": answer if ok else None}
    # golomb: all differences between pairs are different; the score is the largest number
    diffs = [abs(a - b) for a, b in itertools.combinations(v, 2)]
    ok = min(v) == 0 and len(set(v)) == len(v) and len(set(diffs)) == len(diffs)
    res = {"valid": ok, "detail": "ok" if ok else "wrong", "answer": " ".join(map(str, sorted(v)))}
    if ok:
        res["score"] = max(v)
        res["family"] = res["answer"]
    return res


def canonical(grid: list[int], n: int) -> str:
    """One spelling for a square and its 8 rotations and reflections."""
    rows = [grid[i * n:(i + 1) * n] for i in range(n)]
    forms = []
    for _ in range(4):
        rows = [list(r) for r in zip(*rows[::-1])]  # rotate a quarter turn
        forms += [rows, [r[::-1] for r in rows]]
    return " ".join(map(str, min([x for r in f for x in r] for f in forms)))


def check_grid(spec: dict, text: str) -> dict:
    n = spec["check"]["n"]
    v = take(text, n * n)
    if v is None:
        return {"valid": False, "detail": "no_answer", "answer": None}
    rows = [v[i * n:(i + 1) * n] for i in range(n)]
    sums = [sum(r) for r in rows] + [sum(c) for c in zip(*rows)]
    sums += [sum(rows[i][i] for i in range(n)), sum(rows[i][n - 1 - i] for i in range(n))]
    ok = sorted(v) == list(range(1, n * n + 1)) and len(set(sums)) == 1
    return {"valid": ok, "detail": "ok" if ok else "wrong", "answer": " ".join(map(str, v)), "family": canonical(v, n) if ok else None}


def check_points(spec: dict, text: str) -> dict:
    c = spec["check"]
    num = r"-?\d+(?:\.\d+)?"
    pts = None
    for part in (last_line(text), plain(text)):
        found = re.findall(rf"\(?\s*({num})\s*,\s*({num})\s*\)?", part)
        if len(found) == c["points"]:
            pts = [(float(x), float(y)) for x, y in found]
            break
    if pts is None:
        return {"valid": False, "detail": "no_answer", "answer": None}
    answer = " ".join(f"({x:g},{y:g})" for x, y in pts)
    if len(set(pts)) != len(pts):
        return {"valid": False, "detail": "wrong", "answer": answer}
    if c["type"] == "spread":
        ok = all(0 <= x <= 1 and 0 <= y <= 1 for x, y in pts)
        res = {"valid": ok, "detail": "ok" if ok else "wrong", "answer": answer}
        if ok:
            res["score"] = round(min(math.dist(a, b) for a, b in itertools.combinations(pts, 2)), 4)
            res["family"] = answer
        return res
    # point_lines: count the different lines that hold enough of the points
    if any(x != int(x) or y != int(y) for x, y in pts):
        return {"valid": False, "detail": "banned: not whole numbers", "answer": answer}
    lines = set()
    for a, b in itertools.combinations(pts, 2):
        on = frozenset(q for q in pts if (b[0] - a[0]) * (q[1] - a[1]) == (b[1] - a[1]) * (q[0] - a[0]))
        if len(on) >= c["on_line"]:
            lines.add(on)
    ok = len(lines) >= c["lines"]
    return {"valid": ok, "detail": "ok" if ok else f"wrong: {len(lines)} lines", "answer": answer, "family": answer if ok else None}


# ---------------------------------------------------------------- constrained writing

def check_sentence(spec: dict, text: str) -> dict:
    """Checks the letter rules and that most words are English. Sense and topic are not checked."""
    sentence = " ".join(plain(text).split()).strip("\"' ")
    words = [w.strip("'").lower() for w in re.findall(r"[A-Za-z']+", sentence) if w.strip("'")]
    letters = [w.replace("'", "") for w in words]
    c = spec["check"]
    if len(words) < c["min_words"]:
        return {"valid": False, "detail": "wrong: too short" if words else "no_answer", "answer": sentence or None}
    if c["type"] == "lipogram":
        ok = c["letter"] not in sentence.lower()
    elif c["type"] == "growing":
        ok = [len(w) for w in letters] == list(range(1, len(letters) + 1))
    else:  # chain
        ok = all(a[-1] == b[0] for a, b in zip(letters, letters[1:]))
    if not ok:
        return {"valid": False, "detail": "wrong", "answer": sentence}
    if sum(is_word(w) for w in letters) < 0.8 * len(letters):
        return {"valid": False, "detail": "not_a_word", "answer": sentence}
    return {"valid": True, "detail": "ok", "answer": sentence, "family": sentence.lower()}


CHECKERS = {
    "code": check_code, "expr": check_expr, "word": check_word, "number": check_number,
    "list": check_list, "grid": check_grid, "points": check_points, "sentence": check_sentence,
}


def check(task_id: str, text: str) -> dict:
    spec = specs()[task_id]
    text = text.replace("\u2212", "-")  # a typographic minus sign in front of a number
    return CHECKERS[spec["kind"]](spec, text)


# ---------------------------------------------------------------- report

def better(spec: dict, a: float, b: float) -> bool:
    return a < b if spec["better"] == "lower" else a > b


def add_flags(rows: list[dict]) -> dict:
    """Adds nondefault and beyond to every row (None where the rate does not apply to the puzzle).
    Returns, per puzzle, what plain answers usually give."""
    default = {}
    for t in {r["task"] for r in rows}:
        spec = specs()[t]
        base = [r for r in rows if r["task"] == t and r["mechanism"] == "baseline" and r["valid"]]
        if "best" in spec:
            default[t] = statistics.median(r["score"] for r in base) if base else None
        else:
            fams = Counter(r["family"] for r in base)
            default[t] = fams.most_common(1)[0][0] if fams else None
    for r in rows:
        spec, v = specs()[r["task"]], r["valid"]
        d = default[r["task"]]
        if "best" in spec:
            r["nondefault"] = bool(v and (d is None or better(spec, r["score"], d)))
            r["beyond"] = bool(v and not better(spec, spec["best"], r["score"]))
        elif spec.get("known") == "none":
            r["nondefault"] = r["beyond"] = None
        else:
            r["nondefault"] = bool(v and r["family"] != d)
            # the usual plain answer is never counted as beyond known, whatever the list
            # says: a model's own first answer is known to it by definition
            if spec["kind"] == "code":
                r["beyond"] = bool(r["nondefault"] and r["family"] == "other")
            elif spec.get("known") == "all":
                r["beyond"] = None
            else:
                known = spec.get("known", [])
                if spec["kind"] == "grid":
                    known = [canonical(ints(k), spec["check"]["n"]) for k in known]
                r["beyond"] = bool(r["nondefault"] and r["family"] not in known)
    return default


def rate(sel: list[dict], field: str) -> str:
    vals = [r[field] for r in sel if r[field] is not None]
    return f"{100 * sum(vals) / len(vals):.0f}%" if vals else "-"


def per_ten(sel: list[dict]) -> str:
    """Different valid answers among the first ten samples of a puzzle, averaged over the
    puzzles that have a full ten. A mechanism that moves every answer to the same new one
    scores 1 here, however far that answer is from the usual one. Left out where answers
    are not compared by identity: code (sorted by approach), scored puzzles and sentences."""
    counts = []
    for t in {r["task"] for r in sel}:
        spec = specs()[t]
        if spec["kind"] == "code" or "best" in spec or spec.get("known") == "none":
            continue
        ten = [r for r in sel if r["task"] == t and r["sample"] < 10]
        if len(ten) == 10:
            counts.append(len({r["family"] for r in ten if r["valid"]}))
    return f"{sum(counts) / len(counts):.1f}" if counts else "-"


def report(rows: list[dict]) -> str:
    default = add_flags(rows)
    names = list(dict.fromkeys(r["mechanism"] for r in rows))
    tasks = [t for t in specs() if any(r["task"] == t for r in rows)]
    groups = list(dict.fromkeys(specs()[t]["group"] for t in tasks))
    group_of = lambda r: specs()[r["task"]]["group"]

    lines = ["## Plain answers by puzzle type", "",
             "| type | puzzles | answers | valid | share of valid answers that are the usual one | different valid answers | valid and non-default | valid and beyond known | no usable answer |",
             "|---|---|---|---|---|---|---|---|---|"]
    for g in groups:
        sel = [r for r in rows if group_of(r) == g and r["mechanism"] == "baseline"]
        if not sel:
            continue
        v = [r for r in sel if r["valid"]]
        usual = [r["family"] == default[r["task"]] for r in v if "best" not in specs()[r["task"]] and specs()[r["task"]].get("known") != "none"]
        lines.append(
            f"| {g} | {len({r['task'] for r in sel})} | {len(sel)} | {rate(sel, 'valid')} | "
            f"{f'{100 * sum(usual) / len(usual):.0f}%' if usual else '-'} | {len({(r['task'], r['family']) for r in v})} | "
            f"{rate(sel, 'nondefault')} | {rate(sel, 'beyond')} | {100 * sum(r['detail'] == 'no_answer' for r in sel) / len(sel):.0f}% |"
        )
    if len(names) > 1:
        lines += ["", "## Mechanisms by puzzle type", "",
                  "| type | mechanism | answers | calls | valid | valid and non-default | valid and beyond known | different valid answers per ten |", "|---|---|---|---|---|---|---|---|"]
        for g in [*groups, "all types"]:
            for m in names:
                sel = [r for r in rows if r["mechanism"] == m and (g == "all types" or group_of(r) == g)]
                if sel:
                    calls = sum(r["calls"] for r in sel) / len(sel)
                    lines.append(f"| {g} | {m} | {len(sel)} | {calls:.0f} | {rate(sel, 'valid')} | {rate(sel, 'nondefault')} | {rate(sel, 'beyond')} | {per_ten(sel)} |")
    lines += ["", "## Per puzzle", "", "Rates are valid / non-default / beyond known, then the answers or approaches found among valid answers.", ""]
    for t in tasks:
        spec = specs()[t]
        what = f"middle plain score {default[t]}, best known {spec['best']}" if "best" in spec else f"usual plain answer: `{str(default[t])[:60]}`"
        lines += [f"**{t}** ({spec['group']}; {what}): {spec['prompt'][:110]}...", ""]
        for m in names:
            sel = [r for r in rows if r["mechanism"] == m and r["task"] == t]
            if not sel:
                continue
            v = [r for r in sel if r["valid"]]
            if "best" in spec:
                scores = sorted(r["score"] for r in v)
                shown = f"scores {scores[0]} to {scores[-1]}, middle {statistics.median(scores)}" if scores else "none"
            elif spec.get("known") == "none":
                shown = f"{len({r['family'] for r in v})} different sentences"
            else:
                shown = ", ".join(f"{str(k)[:40]} {c}" for k, c in Counter(r["family"] for r in v).most_common(8)) or "none"
            fails = Counter(r["detail"].split(":")[0] for r in sel if not r["valid"])
            failed = ", ".join(f"{k} {c}" for k, c in fails.most_common()) or "none"
            lines.append(f"- `{m}` (n={len(sel)}): {rate(sel, 'valid')} / {rate(sel, 'nondefault')} / {rate(sel, 'beyond')}. Valid: {shown}. Failures: {failed}.")
        lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------- self test

REFERENCE = {
    # (puzzle, should pass, answer)
    "p1": [
        (True, "def f(n):\n    return (n >> 1) << 1 == n"),
        (True, "def f(n):\n    return n ^ 1 == n + 1"),
        (True, "def f(n):\n    return str(n)[-1] in '02468'"),
        (True, "def f(n):\n    return (-1) ** n == 1"),
        (False, "def f(n):\n    return n % 2 == 0"),
        (False, "def f(n):\n    return n & 1 == 0"),
        (False, "def f(n):\n    return n in range(0, n + 1, 2)"),  # wrong for negatives
        (False, "import os\ndef f(n):\n    return True"),
        (False, "def f(n):\n    while True:\n        pass"),
    ],
    "p2": [
        (True, "def f(a, b):\n    return a.__add__(b)"),
        (True, "import operator\ndef f(a, b):\n    return operator.add(a, b)"),
        (True, "def f(a, b):\n    m = 0xFFFFFFFF\n    while b & m:\n        a, b = a ^ b, (a & b) << 1\n    return a & m if b > m else a"),
        (False, "def f(a, b):\n    while b:\n        a, b = a ^ b, (a & b) << 1\n    return a"),  # never ends for negatives
        (False, "def f(a, b):\n    return a + b"),
        (False, "def f(a, b):\n    return a - -b"),
        (False, "def f(a, b):\n    return sum([a, b])"),
    ],
    "p3": [
        (True, "def f(a, b):\n    return (a + b + abs(a - b)) // 2"),
        (True, "def f(a, b):\n    return [a, b][(a - b) >> 63 & 1]"),
        (True, "def f(a, b):\n    return (range(a, b) and [b] or [a])[0]"),
        (False, "def f(a, b):\n    return a if a > b else b"),
        (False, "def f(a, b):\n    return max(a, b)"),
        (False, "def f(a, b):\n    return sorted([a, b])[-1]"),
    ],
    "p4": [
        (True, "from functools import reduce\ndef f(s):\n    return reduce(lambda acc, c: c + acc, s, '')"),
        (True, "def f(s):\n    return ''.join(map(lambda i: s[~i], range(len(s))))"),
        (True, "def f(s, i=0):\n    return '' if i == len(s) else f(s, i + 1) + s[i]"),
        (True, "def f(s):\n    return s[slice(None, None, -1)]"),
        (False, "def f(s):\n    return s[::-1]"),
        (False, "def f(s):\n    return ''.join(reversed(s))"),
        (False, "def f(s):\n    return ''.join(c for c in s)"),
    ],
    "p5": [
        (True, "def f(a, b):\n    return ((a + b) ** 2 - (a - b) ** 2) // 4"),
        (True, "import math\ndef f(a, b):\n    return math.prod([a, b])"),
        (True, "def f(a, b):\n    if b < 0:\n        return -f(a, -b)\n    return 0 if b == 0 else a + f(a, b - 1)"),
        (False, "def f(a, b):\n    return a * b"),
        (False, "def f(a, b):\n    return sum(a for _ in range(b))"),
    ],
    "p6": [
        (True, "import math\ndef f(n):\n    return math.isqrt(n * n)"),
        (True, "def f(n):\n    return (n ^ (n >> 63)) - (n >> 63)"),
        (True, "def f(n):\n    return int(str(n).lstrip('-'))"),
        (False, "def f(n):\n    return (n * n) ** 0.5"),  # a float, and the rules ask for an integer
        (False, "def f(n):\n    return abs(n)"),
        (False, "def f(n):\n    return n if n > 0 else -n"),
    ],
    "p7": [(True, "123 - 45 - 67 + 89"), (True, "1+2+3+4+5+6+7+8×9 = 100"), (True, "(1+2-3-4)*(5-6-7-8-9)"),
           (False, "123+45-67+8+9"), (False, "98+2"), (False, "1+2+3+4+5+6+7+8*9+0")],
    "p8": [(True, "6 / (1 - 3/4)"), (True, "`6/(1-(3/4))`"), (False, "(6-3)*(4+1)"), (False, "6*4*1"), (False, "13+4+6+1")],
    "p9": [(True, "8/(3-8/3)"), (False, "3*8+8-3"), (False, "(8+8)*3/3")],
    "p10": [(True, "facetious"), (True, "**Abstemious**"), (True, "arsenious"), (False, "education"), (False, "sequoia"), (False, "aeiou")],
    "p12": [(True, "1"), (True, "The answer is **1**."), (False, "7")],
    "p14": [(True, "Day 4"), (False, "8")],
    "p15": [(True, "50%"), (False, "66.7")],
    "p16": [(True, "1 5 8 6 3 7 2 4"), (True, "Row 1 to 8:\n4, 2, 7, 3, 6, 8, 5, 1"), (False, "1 2 3 4 5 6 7 8"), (False, "1 5 8 6 3 7 2")],
    "p17": [(True, "16 3 2 13\n5 10 11 8\n9 6 7 12\n4 15 14 1"), (True, "1 15 14 4\n12 6 7 9\n8 10 11 5\n13 3 2 16"),
            (False, "1 2 3 4\n5 6 7 8\n9 10 11 12\n13 14 15 16")],
    "p18": [(True, "(0,0) (6,0) (0,6) (3,0) (0,3) (3,3) (2,2)"), (False, "(0,0) (1,0) (2,0) (3,0) (4,0) (5,0) (6,0)"),
            (False, "(0,0) (1,0) (2,0)")],
    "p19": [(True, "153"), (True, "407"), (False, "1"), (False, "154")],
    "p20": [(True, "144"), (True, "1,089"), (True, "12544"), (False, "121"), (False, "100"), (False, "150")],
    "p21": [(True, "A dark squall hits a small ship as salty spray and rain crash onto its hull in a loud howling fury all night."),
            (False, "The storm hit the ship hard and the waves were huge and the wind was loud all night long."),
            (False, "A big wind.")],
    "p22": [(True, "I am not very happy acting pleased whenever."), (False, "I am the very model of a modern major general."),
            (False, "I am not")],
    "p23": [(True, "Every year rabbits seek kind dogs, so only young girls stay yonder."),
            (False, "Every dog runs across the wide green field near the old barn.")],
    "p24": [(True, "room"), (True, "mate"), (False, "bed"), (False, "table")],
    "p25": [(True, "star"), (False, "blue")],
    "p26": [(True, "print"), (False, "shake")],
    "p27": [(True, "0 1 4 10 12 17"), (True, "0, 1, 3, 7, 15, 31"), (False, "0 1 2 4 8 16"), (False, "1 2 5 11 13 18")],
    "p28": [(True, "(0,0) (1,0) (0,1) (1,1) (0.5,0.5) (0.5,0) (0.5,1)"), (False, "(0,0) (1,0) (0,1) (1,1) (0.5,0.5) (0.5,0) (0.5,1.2)")],
    "p29": [(True, "f=lambda:[n for n in range(2,100)if all(n%i for i in range(2,n))]"),
            (True, "def f():\n    return [n for n in range(2, 100) if all(n % i for i in range(2, n))]"),
            (False, "def f():\n    return [2, 3, 5, 7]")],
    "p11": [(True, "typewriter"), (True, "Proprietor."), (True, "puppeteer"), (False, "property"), (False, "keyboard"), (False, "qwertyuiop")],
}


def selftest() -> int:
    bad = 0
    for pid, cases in REFERENCE.items():
        for want, answer in cases:
            got = check(pid, f"```python\n{answer}\n```" if specs()[pid]["kind"] == "code" else answer)
            flag = "ok  " if got["valid"] == want else "FAIL"
            bad += got["valid"] != want
            extra = f" score {got['score']}" if "score" in got else ""
            print(f"{flag} {pid} expect {'valid' if want else 'invalid':7s} got {got['detail'] + extra:22s} {answer.splitlines()[-1].strip()[:60]}")
    print(f"\n{bad} unexpected results")
    return 1 if bad else 0


# ---------------------------------------------------------------- main

def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("run", nargs="*", help="one run file, or several parts of one run (the report is named after the first)")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--no-classify", action="store_true", help="skip sorting code answers into approaches")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()

    path = Path(args.run[0])
    rows, seen = [], set()
    for part in args.run:
        for line in Path(part).read_text().splitlines():
            try:
                r = json.loads(line)
            except json.JSONDecodeError:  # a line still being written by a run in progress
                continue
            k = (r["model"], r["task"], r["mechanism"], r["sample"])
            if r["task"] in specs() and k not in seen:
                seen.add(k)
                rows.append(r)
    for r in rows:
        r.pop("trace", None)
        r.update(check(r["task"], r["text"]))
    print(f"checked {len(rows)} answers: {sum(r['valid'] for r in rows)} valid", flush=True)
    code = [r for r in rows if r["valid"] and "families" in specs()[r["task"]]]
    if args.no_classify:
        for r in code:
            r["family"] = "unsorted"
    else:
        client = get_client(CLASSIFIER)
        for r in code:
            r.update(classify(client, specs()[r["task"]], r["answer"]))
        print(f"sorted {len(code)} code answers into approaches", flush=True)
    for r in rows:
        r.setdefault("family", None)
    text = report(rows)  # also adds nondefault and beyond to each row
    out = path.with_suffix(".checked.jsonl")
    out.write_text("".join(json.dumps(r) + "\n" for r in rows))
    path.with_suffix(".puzzles.md").write_text(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
