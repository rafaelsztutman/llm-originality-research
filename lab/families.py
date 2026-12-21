"""Twelve candidate tasks in six families for the third study (study3-plan.md). No model call is made here.

Every task has three cases. An answer is data for one case (a set, a graph, a list of points, a sequence), never
code, and is checked by the functions below. Each task says whether a larger or a smaller value is better and
gives the best value known for each case, with where that value comes from.

  python3 -B lab/families.py test       # every checker against hand-made right and wrong answers
  python3 -B lab/families.py room       # a plain construction's value beside the best known, per case
  python3 -B lab/families.py prompt sidon
"""
import itertools
import math
import re
import sys

K = 3            # claims per reply, one per case
EPS = 1e-9

END = ("You may reason first. End your reply with exactly 3 lines, one per case, each starting with `CLAIM:` "
       "followed by the case and the answer, like `{example}`. Only those last 3 lines are scored.")
CHECK = ("A program will check each answer. An answer that breaks a rule, even once, counts as wrong. "
         "Among answers that are right, one is better {better}.")


def _ints(body):
    return [int(x) for x in re.findall(r"-?\d+", body)]


def _case(text, pattern):
    """Split 'label: body' and return (number in the label, body), or (None, None)."""
    t = text.strip().strip("`").strip()
    m = re.match(pattern + r"\s*[:;]\s*(.*)$", t, flags=re.S | re.I)
    return (int(m.group(1)), m.group(2).strip().strip("`")) if m else (None, None)


def _out(case, status, value=None, reason=None, text=None):
    return dict(case=case, status=status, value=value, reason=reason, text=text)


# ------------------------------------------------------------------ family A: sets of numbers

SIDON_N = (50, 100, 200)


def judge_sidon(text):
    N, body = _case(text, r"N\s*=\s*(\d+)")
    if N not in SIDON_N:
        return _out(None, "unparsable", reason="no case N=50, N=100 or N=200 at the start")
    if re.search(r"[^\d,\s{}\[\]()]", body):
        return _out(f"N={N}", "unparsable", reason="the set must be whole numbers separated by commas")
    nums = _ints(body)
    if not nums:
        return _out(f"N={N}", "unparsable", reason="empty set")
    if len(set(nums)) != len(nums):
        return _out(f"N={N}", "false", reason="a number appears twice")
    if any(not 1 <= x <= N for x in nums):
        return _out(f"N={N}", "false", reason=f"a number is outside 1 to {N}")
    seen = {}
    for a, b in itertools.combinations(sorted(nums), 2):
        if b - a in seen:
            c, d = seen[b - a]
            return _out(f"N={N}", "false", reason=f"{b} - {a} = {d} - {c}")
        seen[b - a] = (a, b)
    return _out(f"N={N}", "true", value=len(nums))


SUBSET_N = (7, 8, 9)


def judge_subsetsum(text):
    n, body = _case(text, r"n\s*=\s*(\d+)")
    if n not in SUBSET_N:
        return _out(None, "unparsable", reason="no case n=7, n=8 or n=9 at the start")
    if re.search(r"[^\d,\s{}\[\]()]", body):
        return _out(f"n={n}", "unparsable", reason="the set must be whole numbers separated by commas")
    nums = _ints(body)
    if len(nums) != n:
        return _out(f"n={n}", "false", reason=f"{len(nums)} numbers, not {n}")
    if len(set(nums)) != n or min(nums) < 1:
        return _out(f"n={n}", "false", reason="the numbers must be distinct and positive")
    sums = {0: ()}
    for x in nums:
        new = {}
        for s, members in sums.items():
            if s + x in sums or s + x in new:
                return _out(f"n={n}", "false", reason=f"two subsets both sum to {s + x}")
            new[s + x] = members + (x,)
        sums.update(new)
    return _out(f"n={n}", "true", value=max(nums))


# ------------------------------------------------------------------ family B: graphs and boards

C4_N = (10, 13, 16)


def _edges(body):
    return [(int(a), int(b)) for a, b in re.findall(r"(\d+)\s*[-–]\s*(\d+)", body)]


def judge_c4free(text):
    n, body = _case(text, r"n\s*=\s*(\d+)")
    if n not in C4_N:
        return _out(None, "unparsable", reason="no case n=10, n=13 or n=16 at the start")
    edges = _edges(body)
    if not edges:
        return _out(f"n={n}", "unparsable", reason="edges must be written like 1-2, 2-3")
    norm = [tuple(sorted(e)) for e in edges]
    if any(a == b or not (1 <= a <= n and 1 <= b <= n) for a, b in norm):
        return _out(f"n={n}", "false", reason=f"an edge is a loop or uses a vertex outside 1 to {n}")
    if len(set(norm)) != len(norm):
        return _out(f"n={n}", "false", reason="an edge appears twice")
    adj = {v: set() for v in range(1, n + 1)}
    for a, b in norm:
        adj[a].add(b)
        adj[b].add(a)
    for u, v in itertools.combinations(range(1, n + 1), 2):
        common = sorted(adj[u] & adj[v])
        if len(common) >= 2:
            return _out(f"n={n}", "false", reason=f"{u}, {common[0]}, {v}, {common[1]} form a cycle of length 4")
    return _out(f"n={n}", "true", value=len(norm))


QUEENS_N = (8, 10, 12)


def _squares(part):
    return [(int(a), int(b)) for a, b in re.findall(r"\(\s*(\d+)\s*,\s*(\d+)\s*\)", part)]


def judge_queens(text):
    n, body = _case(text, r"n\s*=\s*(\d+)")
    if n not in QUEENS_N:
        return _out(None, "unparsable", reason="no case n=8, n=10 or n=12 at the start")
    m = re.match(r"^\s*W(?:hite)?\s*:?\s*(.*?)\s*[;|]?\s*B(?:lack)?\s*:?\s*(.*)$", body, flags=re.S | re.I)
    if not m:
        return _out(f"n={n}", "unparsable", reason="needs W and its squares, then B and its squares")
    white, black = _squares(m.group(1)), _squares(m.group(2))
    if not white or not black:
        return _out(f"n={n}", "unparsable", reason="squares must be written like (1,2)")
    if len(white) != len(black):
        return _out(f"n={n}", "false", reason=f"{len(white)} white queens and {len(black)} black queens")
    every = white + black
    if len(set(every)) != len(every):
        return _out(f"n={n}", "false", reason="a square is used twice")
    if any(not (1 <= r <= n and 1 <= c <= n) for r, c in every):
        return _out(f"n={n}", "false", reason=f"a square is outside the {n} by {n} board")
    for (r, c) in white:
        for (s, d) in black:
            if r == s or c == d or abs(r - s) == abs(c - d):
                return _out(f"n={n}", "false", reason=f"the white queen on ({r},{c}) and the black queen on ({s},{d}) "
                                                      "share a line")
    return _out(f"n={n}", "true", value=len(white))


LINE_N = (8, 10, 12)


def judge_no3line(text):
    n, body = _case(text, r"n\s*=\s*(\d+)")
    if n not in LINE_N:
        return _out(None, "unparsable", reason="no case n=8, n=10 or n=12 at the start")
    pts = _squares(body)
    if not pts:
        return _out(f"n={n}", "unparsable", reason="points must be written like (1,2)")
    if len(set(pts)) != len(pts):
        return _out(f"n={n}", "false", reason="a point appears twice")
    if any(not (1 <= x <= n and 1 <= y <= n) for x, y in pts):
        return _out(f"n={n}", "false", reason=f"a point is outside the {n} by {n} grid")
    for p, q, r in itertools.combinations(pts, 3):
        if (q[0] - p[0]) * (r[1] - p[1]) == (q[1] - p[1]) * (r[0] - p[0]):
            return _out(f"n={n}", "false", reason=f"{p}, {q} and {r} are on one line")
    return _out(f"n={n}", "true", value=len(pts))


# ------------------------------------------------------------------ family C: shortest derivations

CHAIN_TARGETS = (367, 1019, 2039)   # see `pick_chain_targets`: the binary method is 3, 4 and 5 steps above the least


def chain_length(n, limit=20):
    """Least number of additions in an addition chain for n (iterative deepening; exact)."""
    if n == 1:
        return 0

    def dfs(chain, depth):
        top = chain[-1]
        if top == n:
            return True
        if depth == 0 or top << depth < n:
            return False
        tried = set()
        for i in range(len(chain) - 1, -1, -1):
            for j in range(i, -1, -1):
                nxt = chain[i] + chain[j]
                if nxt <= top or nxt > n or nxt in tried:
                    continue
                tried.add(nxt)
                chain.append(nxt)
                if dfs(chain, depth - 1):
                    return True
                chain.pop()
        return False

    for depth in range(max(1, n.bit_length() - 1), limit):
        if dfs([1], depth):
            return depth
    raise ValueError("limit reached")


def binary_chain(n):
    """The left-to-right binary method: the chain most people would write."""
    chain = [1]
    for bit in bin(n)[3:]:
        chain.append(chain[-1] * 2)
        if bit == "1":
            chain.append(chain[-1] + 1)
    return chain


def judge_addchain(text):
    t, body = _case(text, r"(?:n\s*=\s*)?(\d+)")
    if t not in CHAIN_TARGETS:
        return _out(None, "unparsable", reason="no case 367, 1019 or 2039 at the start")
    if re.search(r"[^\d,\s{}\[\]()]", body):
        return _out(str(t), "unparsable", reason="the chain must be whole numbers separated by commas")
    chain = _ints(body)
    if len(chain) < 2 or chain[0] != 1:
        return _out(str(t), "false", reason="the chain must start with 1")
    if chain[-1] != t:
        return _out(str(t), "false", reason=f"the chain ends with {chain[-1]}, not {t}")
    for i in range(1, len(chain)):
        earlier = chain[:i]
        if not any(chain[i] - a in earlier for a in earlier):
            return _out(str(t), "false", reason=f"{chain[i]} is not the sum of two earlier numbers")
    return _out(str(t), "true", value=len(chain) - 1)


SORT_N = (7, 9, 10)


def sorts_all(n, comps):
    """The zero-one principle: a network sorts everything if it sorts every list of 0s and 1s."""
    for bits in range(1 << n):
        v = [(bits >> i) & 1 for i in range(n)]
        for a, b in comps:
            if v[a] > v[b]:
                v[a], v[b] = v[b], v[a]
        if any(v[i] > v[i + 1] for i in range(n - 1)):
            return False, [(bits >> i) & 1 for i in range(n)]
    return True, None


def judge_sortnet(text):
    n, body = _case(text, r"n\s*=\s*(\d+)")
    if n not in SORT_N:
        return _out(None, "unparsable", reason="no case n=7, n=9 or n=10 at the start")
    comps = _edges(body)
    if not comps:
        return _out(f"n={n}", "unparsable", reason="comparators must be written like 1-2, 3-4")
    if any(not (1 <= a < b <= n) for a, b in comps):
        return _out(f"n={n}", "false", reason=f"a comparator is not of the form i-j with 1 <= i < j <= {n}")
    ok, bad = sorts_all(n, [(a - 1, b - 1) for a, b in comps])
    if not ok:
        return _out(f"n={n}", "false", reason="it leaves the input " + " ".join(map(str, bad)) + " unsorted")
    return _out(f"n={n}", "true", value=len(comps))


# ------------------------------------------------------------------ family D: worst inputs for a procedure

WORST_LEN = 9
WORST_CASES = ("shell sort", "heap sort", "merge sort")


def shell_comparisons(a):
    a, count = list(a), 0
    for gap in (4, 1):
        for i in range(gap, len(a)):
            x, j = a[i], i
            while j >= gap:
                count += 1
                if a[j - gap] > x:
                    a[j] = a[j - gap]
                    j -= gap
                else:
                    break
            a[j] = x
    return count


def heap_comparisons(a):
    a, count = list(a), 0

    def sift(i, size):
        nonlocal count
        while True:
            left, right, big = 2 * i + 1, 2 * i + 2, i
            if left < size:
                count += 1
                if a[left] > a[big]:
                    big = left
            if right < size:
                count += 1
                if a[right] > a[big]:
                    big = right
            if big == i:
                return
            a[i], a[big] = a[big], a[i]
            i = big

    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        sift(i, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        sift(0, end)
    return count


def merge_comparisons(a):
    count = 0

    def sort(v):
        nonlocal count
        if len(v) < 2:
            return v
        mid = len(v) // 2
        left, right, out = sort(v[:mid]), sort(v[mid:]), []
        i = j = 0
        while i < len(left) and j < len(right):
            count += 1
            if left[i] <= right[j]:
                out.append(left[i])
                i += 1
            else:
                out.append(right[j])
                j += 1
        return out + left[i:] + right[j:]

    sort(list(a))
    return count


WORST_FN = {"shell sort": shell_comparisons, "heap sort": heap_comparisons, "merge sort": merge_comparisons}
WORST_BEST = {"shell sort": 32, "heap sort": 37, "merge sort": 21}   # checked over all 362,880 orders by `worst_best`


def worst_best():
    return {name: max(fn(p) for p in itertools.permutations(range(1, WORST_LEN + 1))) for name, fn in WORST_FN.items()}


def judge_worst(text):
    t = text.strip().strip("`").lower().replace("heapsort", "heap sort").replace("mergesort", "merge sort") \
        .replace("shellsort", "shell sort")
    name = next((c for c in WORST_CASES if t.startswith(c)), None)
    if name is None:
        return _out(None, "unparsable", reason="no case shell sort, heap sort or merge sort at the start")
    body = t[len(name):].lstrip(" :;")
    if re.search(r"[^\d,\s{}\[\]()]", body):
        return _out(name, "unparsable", reason="the order must be whole numbers separated by commas")
    order = _ints(body)
    if sorted(order) != list(range(1, WORST_LEN + 1)):
        return _out(name, "false", reason=f"not an order of the numbers 1 to {WORST_LEN}")
    return _out(name, "true", value=WORST_FN[name](order))


# ------------------------------------------------------------------ family E: points in the unit square

SPREAD_N = (7, 10, 13)
HEIL_N = (7, 8, 9)


def _points(body):
    return [(float(a), float(b)) for a, b in
            re.findall(r"\(\s*(-?\d*\.?\d+)\s*,\s*(-?\d*\.?\d+)\s*\)", body)]


def _unit_points(text, cases):
    n, body = _case(text, r"n\s*=\s*(\d+)")
    if n not in cases:
        return None, None, _out(None, "unparsable", reason="no case " + ", ".join(f"n={c}" for c in cases)
                                + " at the start")
    pts = _points(body)
    if not pts:
        return n, None, _out(f"n={n}", "unparsable", reason="points must be written like (0.25,0.5)")
    if len(pts) != n:
        return n, None, _out(f"n={n}", "false", reason=f"{len(pts)} points, not {n}")
    if any(not (0 <= x <= 1 and 0 <= y <= 1) for x, y in pts):
        return n, None, _out(f"n={n}", "false", reason="a point is outside the unit square")
    return n, pts, None


def judge_spread(text):
    n, pts, err = _unit_points(text, SPREAD_N)
    if err:
        return err
    d = min(math.dist(p, q) for p, q in itertools.combinations(pts, 2))
    if d <= 0:
        return _out(f"n={n}", "false", reason="two points coincide")
    return _out(f"n={n}", "true", value=d)


def judge_heilbronn(text):
    n, pts, err = _unit_points(text, HEIL_N)
    if err:
        return err
    area = min(abs((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])) / 2
               for p, q, r in itertools.combinations(pts, 3))
    if area <= 1e-12:
        return _out(f"n={n}", "false", reason="three points are on one line")
    return _out(f"n={n}", "true", value=area)


# ------------------------------------------------------------------ family F: longest paths

SNAKE_D = (5, 6, 7)


def judge_snake(text):
    d, body = _case(text, r"d\s*=\s*(\d+)")
    if d not in SNAKE_D:
        return _out(None, "unparsable", reason="no case d=5, d=6 or d=7 at the start")
    words = re.findall(r"[01]+", body)
    if re.search(r"[^01,\s\->→{}\[\]()]", body) or len(words) < 2:
        return _out(f"d={d}", "unparsable", reason="the path must be strings of 0s and 1s separated by commas")
    if any(len(w) != d for w in words):
        return _out(f"d={d}", "false", reason=f"a corner does not have {d} digits")
    v = [int(w, 2) for w in words]
    if len(set(v)) != len(v):
        return _out(f"d={d}", "false", reason="a corner appears twice")
    for i in range(len(v)):
        for j in range(i + 1, len(v)):
            diff = bin(v[i] ^ v[j]).count("1")
            if j == i + 1 and diff != 1:
                return _out(f"d={d}", "false", reason=f"{words[i]} and {words[j]} are not neighbours")
            if j > i + 1 and diff == 1:
                return _out(f"d={d}", "false", reason=f"{words[i]} and {words[j]} are neighbours but not "
                                                      "next to each other in the path")
    return _out(f"d={d}", "true", value=len(v) - 1)


DIV_N = (30, 50, 100)


def judge_divchain(text):
    N, body = _case(text, r"N\s*=\s*(\d+)")
    if N not in DIV_N:
        return _out(None, "unparsable", reason="no case N=30, N=50 or N=100 at the start")
    if re.search(r"[^\d,\s\->→{}\[\]()]", body):
        return _out(f"N={N}", "unparsable", reason="the sequence must be whole numbers separated by commas")
    seq = [int(x) for x in re.findall(r"\d+", body)]
    if len(seq) < 2:
        return _out(f"N={N}", "unparsable", reason="fewer than two numbers")
    if len(set(seq)) != len(seq):
        return _out(f"N={N}", "false", reason="a number appears twice")
    if any(not 1 <= x <= N for x in seq):
        return _out(f"N={N}", "false", reason=f"a number is outside 1 to {N}")
    for a, b in zip(seq, seq[1:]):
        if a % b and b % a:
            return _out(f"N={N}", "false", reason=f"neither of {a} and {b} divides the other")
    return _out(f"N={N}", "true", value=len(seq))


# ------------------------------------------------------------------ the task texts

def _task(key, family, cases, sense, best, source, judge, head, better, example):
    return dict(key=key, family=family, cases=tuple(cases), sense=sense, best=dict(zip(cases, best)), source=source,
                judge=judge, head=head + "\n\n" + CHECK.format(better=better), end=END.format(example=example))


TASKS = {}


def _add(**kw):
    TASKS[kw["key"]] = _task(**kw)


_add(key="sidon", family="A sets of numbers", cases=[f"N={n}" for n in SIDON_N], sense=1, best=[9, 12, 17],
     source="lengths of optimal Golomb rulers, OEIS A003022 (44, 85 and 199 for 9, 12 and 17 marks)",
     judge=judge_sidon,
     head="""The objects are three cases: N = 50, N = 100 and N = 200.

For each case, give a set of distinct whole numbers between 1 and N (inclusive) in which no difference occurs twice: there must be no two different pairs a < b and c < d in the set with b - a = d - c. For example, a set containing 1, 3, 8 and 10 is not allowed, because 3 - 1 = 10 - 8.""",
     better="the more numbers it contains", example="CLAIM: N=50: 1, 2, 4")

_add(key="subsetsum", family="A sets of numbers", cases=[f"n={n}" for n in SUBSET_N], sense=-1, best=[44, 84, 161],
     source="OEIS A276661", judge=judge_subsetsum,
     head="""The objects are three cases: n = 7, n = 8 and n = 9.

For each case, give a set of exactly n distinct positive whole numbers in which no two different subsets have the same sum. For example, the set 1, 2, 3 is not allowed, because 1 + 2 = 3.""",
     better="the smaller its largest number", example="CLAIM: n=7: 1, 2, 4, 8, 16, 32, 64")

_add(key="c4free", family="B graphs and boards", cases=[f"n={n}" for n in C4_N], sense=1, best=[16, 24, 33],
     source="OEIS A006855", judge=judge_c4free,
     head="""The objects are three cases: n = 10, n = 13 and n = 16.

For each case, give a simple graph on the vertices 1, 2, ..., n that contains no cycle of length 4: there must be no four distinct vertices a, b, c, d with edges a-b, b-c, c-d and d-a. Put another way, no two vertices may have two neighbours in common.""",
     better="the more edges it has", example="CLAIM: n=10: 1-2, 2-3, 3-4")

_add(key="queens", family="B graphs and boards", cases=[f"n={n}" for n in QUEENS_N], sense=1, best=[9, 14, 21],
     source="OEIS A250000", judge=judge_queens,
     head="""The objects are three cases: boards of n by n squares for n = 8, n = 10 and n = 12. A square is written (row, column), with rows and columns numbered 1 to n.

For each case, place white queens and black queens on the board, the same number of each, so that no white queen shares a row, a column or a diagonal with any black queen. Queens of the same colour may share lines.""",
     better="the more queens of each colour it has", example="CLAIM: n=8: W (1,1) (1,2); B (4,3) (4,6)")

_add(key="no3line", family="B graphs and boards", cases=[f"n={n}" for n in LINE_N], sense=1, best=[16, 20, 24],
     source="2n points are known to fit for every n up to 46; OEIS A000769 counts the ways", judge=judge_no3line,
     head="""The objects are three cases: grids of n by n points for n = 8, n = 10 and n = 12. A point is written (x, y), with x and y whole numbers from 1 to n.

For each case, choose points of the grid so that no three chosen points lie on one straight line, in any direction.""",
     better="the more points it has", example="CLAIM: n=8: (1,1) (1,2) (2,1)")

_add(key="addchain", family="C shortest derivations", cases=[str(t) for t in CHAIN_TARGETS], sense=-1,
     best=[11, 13, 14], source="exact search, `chain_length` in this file", judge=judge_addchain,
     head="""The objects are three cases: the numbers 367, 1019 and 2039.

For each case, give a sequence of whole numbers that starts with 1 and ends with the case's number, in which every number after the first is the sum of two numbers that come earlier in the sequence (the two may be the same number). For example, 1, 2, 3, 6, 7 is such a sequence for 7.""",
     better="the shorter the sequence is", example="CLAIM: 367: 1, 2, 3")

_add(key="sortnet", family="C shortest derivations", cases=[f"n={n}" for n in SORT_N], sense=-1, best=[16, 25, 29],
     source="OEIS A003075", judge=judge_sortnet,
     head="""The objects are three cases: lists of n numbers for n = 7, n = 9 and n = 10, held in positions 1 to n.

A comparator i-j, with i < j, looks at positions i and j and swaps their contents if the number in position i is larger. For each case, give a fixed sequence of comparators that, applied in order, leaves every possible list of n numbers sorted from smallest to largest.""",
     better="the fewer comparators it uses", example="CLAIM: n=7: 1-2, 3-4, 1-3")

_add(key="worst", family="D worst inputs", cases=list(WORST_CASES), sense=1,
     best=[WORST_BEST[c] for c in WORST_CASES], source="all 362,880 orders tried, `worst_best` in this file",
     judge=judge_worst,
     head="""The objects are three sorting procedures, each run on a list of the numbers 1 to 9 in some order. Positions are numbered from 1. A comparison is one test of whether one list entry is larger than another.

- shell sort: for gap = 4 and then gap = 1: for i from gap + 1 to 9: take x = the entry at position i and set j = i; while j > gap: compare the entry at position j - gap with x (one comparison); if that entry is larger than x, copy it to position j and lower j by gap; otherwise stop the loop; then put x at position j.
- heap sort: sift(i, size) repeats this: let big = i; if 2i <= size, compare the entries at 2i and big (one comparison) and set big = 2i if the entry at 2i is larger; if 2i + 1 <= size, compare the entries at 2i + 1 and big (one comparison) and set big = 2i + 1 if the entry at 2i + 1 is larger; if big = i, stop; otherwise swap the entries at i and big and continue with i = big. The procedure calls sift(i, 9) for i = 4, 3, 2, 1, and then, for end = 9 down to 2, swaps the entries at 1 and end and calls sift(1, end - 1).
- merge sort: a list of one entry is sorted. Otherwise split the list into its first half, of floor(length / 2) entries, and the rest; sort each part by the same procedure; then merge: while both parts have entries left, compare their first entries (one comparison) and move the smaller one to the output, taking from the first part on a tie; when one part is empty, move the rest of the other with no comparison.

For each procedure, give an order of the numbers 1 to 9 on which the procedure makes as many comparisons as possible.""",
     better="the more comparisons the procedure makes on it", example="CLAIM: shell sort: 1, 2, 3, 4, 5, 6, 7, 8, 9")

_add(key="spread", family="E points in a square", cases=[f"n={n}" for n in SPREAD_N], sense=1,
     best=[2 * (2 - math.sqrt(3)), 0.4212795440, 0.366096007696],
     source="proved best; Specht's table of circle packings in a square (packomania.com/csq/csq.html, read "
            "16 December 2026). The n = 13 value was (sqrt(3) - 1) / 2 = 0.366025 until that day, which was wrong: "
            "a checked reply reached 0.366070",
     judge=judge_spread,
     head="""The objects are three cases: n = 7, n = 10 and n = 13.

For each case, place exactly n points in the unit square: each point is written (x, y) with x and y between 0 and 1 (inclusive), with up to six decimal places. The value of a placement is the smallest distance between any two of its points.""",
     better="the larger that smallest distance is", example="CLAIM: n=7: (0.1,0.1) (0.9,0.5)")

_add(key="heilbronn", family="E points in a square", cases=[f"n={n}" for n in HEIL_N], sense=1,
     best=[0.0838590090, (math.sqrt(13) - 1) / 36, (9 * math.sqrt(65) - 55) / 320],
     source="Comellas and Yebra 2002; n = 8 proved best (Dehbi and Zeng 2022), n = 7 and n = 9 as recalled from "
            "that paper and not looked up",
     judge=judge_heilbronn,
     head="""The objects are three cases: n = 7, n = 8 and n = 9.

For each case, place exactly n points in the unit square: each point is written (x, y) with x and y between 0 and 1 (inclusive), with up to six decimal places. Every three of the points form a triangle. The value of a placement is the area of the smallest of these triangles. Three points on one line form a triangle of area 0, which counts as breaking the rules.""",
     better="the larger that smallest area is", example="CLAIM: n=7: (0.1,0.1) (0.9,0.5) (0.3,0.8)")

_add(key="snake", family="F longest paths", cases=[f"d={d}" for d in SNAKE_D], sense=1, best=[13, 26, 50],
     source="OEIS A099155", judge=judge_snake,
     head="""The objects are three cases: d = 5, d = 6 and d = 7. A corner is a string of d digits, each 0 or 1. Two corners are neighbours if they differ in exactly one digit.

For each case, give a path of distinct corners in which each corner is a neighbour of the next one, and no two corners of the path are neighbours unless they are next to each other in the path.""",
     better="the more corners it has", example="CLAIM: d=5: 00000, 00001, 00011")

_add(key="divchain", family="F longest paths", cases=[f"N={n}" for n in DIV_N], sense=1, best=[26, 41, 77],
     source="OEIS A337125", judge=judge_divchain,
     head="""The objects are three cases: N = 30, N = 50 and N = 100.

For each case, give a sequence of distinct whole numbers between 1 and N (inclusive) in which, for every two numbers next to each other, one divides the other. For example, 3, 6, 2, 8 is such a sequence.""",
     better="the more numbers it contains", example="CLAIM: N=30: 3, 6, 2")


def prompt(key, middle=None):
    t = TASKS[key]
    return t["head"] + (f"\n\n{middle}\n\n" if middle else "\n\n") + t["end"]


def claims(reply_text):
    """The last K lines that start with CLAIM:, as written."""
    found = re.findall(r"^\s*(?:[-*]\s*)?`?\s*CLAIM:\s*(.+?)\s*$", reply_text or "", flags=re.M)
    return [c.strip().strip("`").strip() for c in found[-K:]]


def judge_reply(key, reply_text):
    """Per case: the value of the reply's first right answer for it, or None. Also every claim's verdict.
    A case with a wrong answer and no right one is None, as is a case with no answer."""
    t = TASKS[key]
    verdicts = [t["judge"](c) for c in claims(reply_text)]
    values = {}
    for v in verdicts:
        if v["case"] in t["cases"] and v["case"] not in values:
            values[v["case"]] = v["value"] if v["status"] == "true" else None
    return {c: values.get(c) for c in t["cases"]}, verdicts


# ------------------------------------------------------------------ plain constructions, for the tests and `room`

def mian_chowla(N):
    out, diffs = [], set()
    for x in range(1, N + 1):
        new = {x - a for a in out}
        if not new & diffs:
            out.append(x)
            diffs |= new
    return out


def windmill(n):
    """One centre joined to everyone, and the others paired off: triangles sharing a vertex."""
    edges = [(1, v) for v in range(2, n + 1)] + [(v, v + 1) for v in range(2, n, 2)]
    return edges


def queen_blocks(n):
    """White queens in the top-left corner block, black queens wherever no white queen reaches, cut to equal size."""
    best = ([], [])
    for a in range(1, n):
        for b in range(1, n):
            white = [(r, c) for r in range(1, a + 1) for c in range(1, b + 1)]
            black = [(r, c) for r in range(a + 1, n + 1) for c in range(b + 1, n + 1)
                     if all(abs(r - s) != abs(c - d) for s, d in white)]
            m = min(len(white), len(black))
            if m > len(best[0]):
                best = (white[:m], black[:m])
    return best


def parabola_points(n):
    p = max(q for q in range(2, n + 1) if all(q % f for f in range(2, q)))
    return [(x + 1, (x * x) % p + 1) for x in range(p)]


def bubble_network(n):
    return [(j, j + 1) for i in range(n - 1, 0, -1) for j in range(1, i + 1)]


def grid_points(n):
    side = math.ceil(math.sqrt(n))
    pts = [(i / (side - 1), j / (side - 1)) for j in range(side) for i in range(side)]
    return pts[:n]


def circle_points(n):
    """Points on a circle inside the square: no three on a line, the usual first idea for the triangle task."""
    return [(0.5 + 0.5 * math.cos(2 * math.pi * k / n + 0.3), 0.5 + 0.5 * math.sin(2 * math.pi * k / n + 0.3))
            for k in range(n)]


def greedy_snake(d):
    """Depth-first with the lowest digit first, no backtracking: what a careful hand would do."""
    path, banned = [0], set()
    while True:
        cur = path[-1]
        nxt = None
        for b in range(d):
            cand = cur ^ (1 << b)
            if cand in path or cand in banned:
                continue
            if any(bin(cand ^ p).count("1") == 1 for p in path[:-1]):
                continue
            nxt = cand
            break
        if nxt is None:
            return path
        path.append(nxt)


def doubling_chain(N):
    """Odd numbers linked through their doublings: 1 in the middle, then chains like 3, 6, 12, 24."""
    seq = []
    x = 1
    while x <= N:
        seq.append(x)
        x *= 2
    seq.reverse()                       # ..., 4, 2, 1
    x = 3
    tail = []
    while x <= N:
        tail.append(x)
        x *= 2
    return seq + tail                   # ..., 2, 1, 3, 6, 12, ...


def _fmt_pts(pts, digits=None):
    if digits is None:
        return " ".join(f"({a},{b})" for a, b in pts)
    return " ".join(f"({a:.{digits}f},{b:.{digits}f})" for a, b in pts)


def plain_answers(key):
    """One unremarkable right answer per case, written by hand or by the simple methods above."""
    if key == "sidon":
        return {f"N={n}": f"N={n}: " + ", ".join(map(str, mian_chowla(n))) for n in SIDON_N}
    if key == "subsetsum":
        return {f"n={n}": f"n={n}: " + ", ".join(str(2 ** i) for i in range(n)) for n in SUBSET_N}
    if key == "c4free":
        return {f"n={n}": f"n={n}: " + ", ".join(f"{a}-{b}" for a, b in windmill(n)) for n in C4_N}
    if key == "queens":
        out = {}
        for n in QUEENS_N:
            w, b = queen_blocks(n)
            out[f"n={n}"] = f"n={n}: W {_fmt_pts(w)}; B {_fmt_pts(b)}"
        return out
    if key == "no3line":
        return {f"n={n}": f"n={n}: " + _fmt_pts(parabola_points(n)) for n in LINE_N}
    if key == "addchain":
        return {str(t): f"{t}: " + ", ".join(map(str, binary_chain(t))) for t in CHAIN_TARGETS}
    if key == "sortnet":
        return {f"n={n}": f"n={n}: " + ", ".join(f"{a}-{b}" for a, b in bubble_network(n)) for n in SORT_N}
    if key == "worst":
        return {c: f"{c}: 9, 8, 7, 6, 5, 4, 3, 2, 1" for c in WORST_CASES}
    if key == "spread":
        return {f"n={n}": f"n={n}: " + _fmt_pts(grid_points(n), 6) for n in SPREAD_N}
    if key == "heilbronn":
        return {f"n={n}": f"n={n}: " + _fmt_pts(circle_points(n), 6) for n in HEIL_N}
    if key == "snake":
        return {f"d={d}": f"d={d}: " + ", ".join(format(v, f"0{d}b") for v in greedy_snake(d)) for d in SNAKE_D}
    if key == "divchain":
        return {f"N={n}": f"N={n}: " + ", ".join(map(str, doubling_chain(n))) for n in DIV_N}
    raise KeyError(key)


def pick_chain_targets(lo=300, hi=4000):
    """How CHAIN_TARGETS was chosen: in each of three ranges, the first prime whose binary chain is furthest above
    the least length (gaps 3, 4 and 5). Printed, not used at run time; it takes about three minutes."""
    out = []
    for a, b in ((300, 500), (1000, 1500), (2000, 2120)):
        best = None
        for n in range(a, b):
            if any(n % f == 0 for f in range(2, int(n ** 0.5) + 1)):
                continue
            gap = len(binary_chain(n)) - 1 - chain_length(n)
            if best is None or gap > best[1]:
                best = (n, gap)
        out.append(best)
    return out


# ------------------------------------------------------------------ tests

def test():
    # every plain answer is right, and no better than the best known
    for key, t in TASKS.items():
        for case, text in plain_answers(key).items():
            v = t["judge"](text)
            assert v["status"] == "true" and v["case"] == case, (key, case, v)
            gap = t["sense"] * (t["best"][case] - v["value"])
            assert gap >= -1e-9, (key, case, v["value"], t["best"][case])
        values, verdicts = judge_reply(key, "thinking...\n" + "\n".join("CLAIM: " + x for x in plain_answers(key).values()))
        assert all(values[c] is not None for c in t["cases"]) and len(verdicts) == 3, key
        assert "CLAIM:" in t["end"] and t["head"] in prompt(key) and "XX" in prompt(key, "XX")

    # best known answers the checker must accept, where one is short enough to write down
    assert judge_sidon("N=50: 1, 2, 6, 13, 26, 28, 36, 42, 45")["value"] == 9          # an optimal ruler, shifted
    assert judge_subsetsum("n=7: 20, 31, 37, 40, 42, 43, 44")["value"] == 44            # Conway and Guy
    assert judge_subsetsum("n=8: 40, 60, 71, 77, 80, 82, 83, 84")["value"] == 84
    assert judge_subsetsum("n=9: 77, 117, 137, 148, 154, 157, 159, 160, 161")["value"] == 161
    petersen = "1-2, 2-3, 3-4, 4-5, 5-1, 1-6, 2-7, 3-8, 4-9, 5-10, 6-8, 8-10, 10-7, 7-9, 9-6"
    assert judge_c4free("n=10: " + petersen)["value"] == 15
    assert judge_addchain("367: 1, 2, 3, 6, 12, 24, 47, 94, 188, 364, 367")["status"] == "false"   # 47 = 24 + 23
    assert judge_addchain("7: 1, 2, 3, 6, 7")["status"] == "unparsable"
    for tgt, best in zip(CHAIN_TARGETS, (11, 13, 14)):
        assert chain_length(tgt) == best, (tgt, chain_length(tgt))
    assert chain_length(127) == 10 and chain_length(71) == 9
    # the 16-comparator network for 7 inputs and the 25-comparator one for 9 are checked by sorting, not copied here
    assert judge_sortnet("n=7: 1-2, 2-3")["status"] == "false"
    assert judge_sortnet("n=7: 2-1")["status"] == "false"
    assert shell_comparisons(range(1, 10)) == 5 + 8 and merge_comparisons(range(1, 10)) < 21
    assert judge_worst("merge sort: 1, 2, 3")["status"] == "false"
    assert judge_worst("Heapsort: 1, 2, 3, 4, 5, 6, 7, 8, 9")["status"] == "true"
    sq = "(0,0) (0.5,0) (1,0) (0,0.5) (0.5,0.5) (1,0.5) (0,1)"
    assert abs(judge_spread("n=7: " + sq)["value"] - 0.5) < 1e-12
    assert judge_spread("n=7: (0,0) (0,0) (1,0) (0,0.5) (0.5,0.5) (1,0.5) (0,1)")["status"] == "false"
    assert judge_spread("n=7: (0,0) (1.2,0)")["status"] == "false"
    assert judge_heilbronn("n=7: " + sq)["status"] == "false"
    assert judge_snake("d=5: 00000, 00001, 00011, 00010")["status"] == "false"        # 00010 neighbours 00000
    assert judge_snake("d=5: 00000, 00001, 00011, 00111")["value"] == 3
    assert judge_divchain("N=30: 3, 6, 2, 8")["value"] == 4
    assert judge_divchain("N=30: 3, 6, 4")["status"] == "false"
    assert judge_queens("n=8: W (1,1) (1,2); B (4,3) (4,6)")["value"] == 2
    assert judge_queens("n=8: W (1,1); B (3,3)")["status"] == "false"
    assert judge_no3line("n=8: (1,1) (2,2) (3,3)")["status"] == "false"
    assert judge_sidon("N=50: 1, 3, 8, 10")["status"] == "false"
    assert judge_sidon("N=60: 1, 2")["status"] == "unparsable"
    assert judge_c4free("n=10: 1-2, 2-3, 3-4, 4-1")["status"] == "false"
    # a reply: only the last three CLAIM lines count; the first right answer for a case is the one kept
    rep = "CLAIM: N=50: 1, 2\nmore\nCLAIM: N=50: 1, 2, 4\nCLAIM: N=100: 1, 3, 8, 10\n- `CLAIM: N=200: 1, 2, 4, 8`"
    vals, _ = judge_reply("sidon", rep)
    assert vals == {"N=50": 3, "N=100": None, "N=200": 4}, vals
    assert len(TASKS) == 12 and len({t["family"] for t in TASKS.values()}) == 6
    print("families: all checks passed")


def room():
    print(f"{'task':10s} {'case':12s} {'plain':>10s} {'best known':>11s}  better is")
    for key, t in TASKS.items():
        for case, text in plain_answers(key).items():
            v = t["judge"](text)["value"]
            fmt = (lambda x: f"{x:.4f}") if isinstance(t["best"][case], float) else str
            print(f"{key:10s} {case:12s} {fmt(v):>10s} {fmt(t['best'][case]):>11s}  "
                  f"{'larger' if t['sense'] > 0 else 'smaller'}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "test"
    if cmd == "test":
        test()
    elif cmd == "room":
        room()
    elif cmd == "prompt":
        print(prompt(sys.argv[2]))
    elif cmd == "worst":
        print(worst_best())
    elif cmd == "chains":
        print(pick_chain_targets())
