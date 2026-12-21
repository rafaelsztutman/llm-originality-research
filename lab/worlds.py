"""Finite worlds. Every object is listed and every quantity is computed here.

A world is a list of objects (dicts of numbers) plus the text shown to the model.
"""
from dataclasses import dataclass
from functools import lru_cache


@dataclass
class World:
    name: str
    blurb: str          # shown to the model
    quantities: dict    # name -> description shown to the model
    objects: list       # list of dicts: quantity name -> number, plus 'label'
    rule: str = None    # rule worlds only: the property every claimed condition must guarantee
    construct: str = None   # construction worlds only (decision 10): key into construct.SPECS


def integers(N=20000):
    spf = list(range(N + 1))
    for i in range(2, int(N ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, N + 1, i):
                if spf[j] == j:
                    spf[j] = i
    objects = []
    for n in range(2, N + 1):
        f, m = {}, n
        while m > 1:
            p = spf[m]
            f[p] = f.get(p, 0) + 1
            m //= p
        d, rad = 1, 1
        for p, a in f.items():
            d *= a + 1
            rad *= p
        objects.append(dict(label=f"n={n}", n=n, d=d, omega=len(f),
                            bigomega=sum(f.values()), spf=min(f), gpf=max(f), rad=rad))
    return World(
        name="integers",
        blurb=f"The objects are the integers n from 2 to {N}.",
        quantities={
            "n": "the integer itself",
            "d": "the number of positive divisors of n",
            "omega": "the number of distinct prime factors of n",
            "bigomega": "the number of prime factors of n counted with multiplicity",
            "spf": "the smallest prime factor of n",
            "gpf": "the largest prime factor of n",
            "rad": "the product of the distinct prime factors of n",
        },
        objects=objects,
    )


LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def _rotate(b):
    # new[r][c] = old[2-c][r]
    return "".join(b[(2 - c) * 3 + r] for r in range(3) for c in range(3))


def _reflect(b):
    return "".join(b[r * 3 + (2 - c)] for r in range(3) for c in range(3))


def _canon(b):
    out, cur = [], b
    for _ in range(4):
        out.append(cur)
        out.append(_reflect(cur))
        cur = _rotate(cur)
    return min(out)


def _win(b, p):
    return any(b[i] == p and b[j] == p and b[k] == p for i, j, k in LINES)


def _mover(b):
    return "X" if b.count("X") == b.count("O") else "O"


def _place(b, i, p):
    return b[:i] + p + b[i + 1:]


@lru_cache(maxsize=None)
def _value(b):
    """Best result for the player to move: 1 win, 0 draw, -1 loss."""
    p = _mover(b)
    return max(_move_value(b, i, p) for i in range(9) if b[i] == ".")


def _move_value(b, i, p):
    c = _place(b, i, p)
    if _win(c, p):
        return 1
    if "." not in c:
        return 0
    return -_value(c)


def tictactoe():
    seen, live, terminal = set(), set(), set()
    stack = ["........."]
    while stack:
        b = stack.pop()
        if b in seen:
            continue
        seen.add(b)
        if _win(b, "X") or _win(b, "O") or "." not in b:
            terminal.add(_canon(b))
            continue
        live.add(_canon(b))
        p = _mover(b)
        stack.extend(_place(b, i, p) for i in range(9) if b[i] == ".")
    objects = []
    for b in sorted(live):
        p = _mover(b)
        q = "O" if p == "X" else "X"
        empties = [i for i in range(9) if b[i] == "."]
        best = _value(b)
        lines = [(b[i], b[j], b[k]) for i, j, k in LINES]
        objects.append(dict(
            label=f"{b[0:3]}/{b[3:6]}/{b[6:9]} {p} to move",
            e=len(empties),
            mine=b.count(p),
            theirs=b.count(q),
            open_mine=sum(1 for ln in lines if q not in ln),
            open_theirs=sum(1 for ln in lines if p not in ln),
            threats_mine=sum(1 for ln in lines if ln.count(p) == 2 and ln.count(".") == 1),
            threats_theirs=sum(1 for ln in lines if ln.count(q) == 2 and ln.count(".") == 1),
            wins=sum(1 for i in empties if _win(_place(b, i, p), p)),
            blocks=sum(1 for i in empties if _win(_place(b, i, q), q)),
            good=sum(1 for i in empties if _move_value(b, i, p) == best),
        ))
    w = World(
        name="tictactoe",
        blurb=(f"The objects are the {len(objects)} tic-tac-toe positions that can occur in play and "
               "in which the game is not yet over, counted once up to rotation and reflection. "
               "In each position one player is about to move: call that player the mover and the "
               "other the opponent. A line is any of the 8 rows, columns and diagonals."),
        quantities={
            "e": "the number of empty cells",
            "mine": "the number of the mover's marks",
            "theirs": "the number of the opponent's marks",
            "open_mine": "the number of lines that contain no opponent mark",
            "open_theirs": "the number of lines that contain no mover mark",
            "threats_mine": "the number of lines with two mover marks and one empty cell",
            "threats_theirs": "the number of lines with two opponent marks and one empty cell",
            "wins": "the number of empty cells where the mover would win at once",
            "blocks": "the number of empty cells where the opponent would win at once if it were their move",
            "good": ("the number of legal moves that are optimal, meaning they keep the mover's best "
                     "achievable result (win, draw or loss) when both sides play perfectly afterwards"),
        },
        objects=objects,
    )
    w.n_terminal = len(terminal)
    return w


def _rule_world(base, name, hidden, has, rule):
    """Transfer task (decision 8): conditions that guarantee a property, scored by coverage.
    `miss` is 0 where the property holds and 1 elsewhere; the quantity behind the property is hidden."""
    objects = [dict(o, miss=0 if has(o) else 1) for o in base.objects]
    quantities = {k: v for k, v in base.quantities.items() if k != hidden}
    return World(name=name, blurb=base.blurb, quantities=quantities, objects=objects, rule=rule)


def integers_rule():
    return _rule_world(integers(), "integers_rule", "d", lambda o: o["d"] & (o["d"] - 1) == 0,
                       "the number of positive divisors of n is a power of 2 (1, 2, 4, 8, 16, ...).")


def tictactoe_rule():
    return _rule_world(tictactoe(), "tictactoe_rule", "good", lambda o: o["good"] == 1,
                       "the mover has exactly one optimal move, where a move is optimal if it keeps the "
                       "mover's best achievable result (win, draw or loss) when both sides play perfectly "
                       "afterwards.")


def _construct_world(key):
    """Construction worlds (decision 10): three cases; the task text and checker live in construct.py."""
    from construct import SPECS
    return World(name=key, blurb="", quantities={}, objects=[dict(label=c) for c in SPECS[key]["cases"]],
                 construct=key)


def ap_free():
    return _construct_world("ap_free")


def routing():
    return _construct_world("routing")


# ---------------------------------------------------------------- confirming batch (9 December 2026)
# Two worlds no mechanism has been run on. They were written before any model call on them.


def _longest_increasing(p):
    best = []
    for i, x in enumerate(p):
        best.append(1 + max((best[j] for j in range(i) if p[j] < x), default=0))
    return max(best)


def permutations(N=7):
    from itertools import permutations as perms
    objects = []
    for n in range(2, N + 1):
        for p in perms(range(1, n + 1)):
            seen, cyc = set(), 0
            for i in range(n):
                if i not in seen:
                    cyc += 1
                    while i not in seen:
                        seen.add(i)
                        i = p[i] - 1
            objects.append(dict(
                label="".join(map(str, p)), n=n,
                inv=sum(1 for i in range(n) for j in range(i + 1, n) if p[i] > p[j]),
                des=sum(1 for i in range(n - 1) if p[i] > p[i + 1]),
                lds=_longest_increasing([-x for x in p]),
                cyc=cyc,
                fix=sum(1 for i in range(n) if p[i] == i + 1),
                first=p[0], last=p[-1],
                lis=_longest_increasing(p)))
    return World(
        name="permutations",
        blurb=(f"The objects are the permutations of 1, 2, ..., n for n from 2 to {N}, each written as a sequence "
               f"p(1), p(2), ..., p(n): {len(objects):,} permutations in all."),
        quantities={
            "n": "the length of the permutation",
            "lis": "the length of the longest increasing subsequence (the entries need not be adjacent)",
            "lds": "the length of the longest decreasing subsequence (the entries need not be adjacent)",
            "inv": "the number of inversions: pairs of positions i < j with p(i) > p(j)",
            "des": "the number of descents: positions i with p(i) > p(i+1)",
            "cyc": "the number of cycles when the permutation is written as a product of disjoint cycles, "
                   "fixed points included",
            "fix": "the number of fixed points: positions i with p(i) = i",
            "first": "the first entry, p(1)",
            "last": "the last entry, p(n)",
        },
        objects=objects,
    )


def graphs(N=6):
    objects = []
    for n in range(3, N + 1):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        subsets = range(1 << n)
        for mask in range(1 << len(pairs)):
            adj = [0] * n
            for b, (i, j) in enumerate(pairs):
                if mask >> b & 1:
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
            ecc = []
            for s in range(n):               # breadth-first search from every vertex
                seen, frontier, d = 1 << s, 1 << s, 0
                while True:
                    nxt = 0
                    for v in range(n):
                        if frontier >> v & 1:
                            nxt |= adj[v]
                    nxt &= ~seen
                    if not nxt:
                        break
                    seen |= nxt
                    frontier = nxt
                    d += 1
                if seen != (1 << n) - 1:
                    ecc = None
                    break
                ecc.append(d)
            if ecc is None:                  # not connected
                continue
            deg = [bin(a).count("1") for a in adj]
            alpha = max(bin(s).count("1") for s in subsets
                        if all(not (s >> v & 1) or not (adj[v] & s) for v in range(n)))
            tri = sum(1 for i, j in pairs if adj[i] >> j & 1
                      for k in range(j + 1, n) if adj[i] >> k & 1 and adj[j] >> k & 1)
            edges = " ".join(f"{i + 1}{j + 1}" for b, (i, j) in enumerate(pairs) if mask >> b & 1)
            objects.append(dict(label=f"n={n} edges {edges}", n=n, m=bin(mask).count("1"),
                                maxdeg=max(deg), mindeg=min(deg), leaves=deg.count(1), tri=tri,
                                diam=max(ecc), alpha=alpha))
    return World(
        name="graphs",
        blurb=(f"The objects are the connected simple graphs on the vertex sets {{1, ..., n}} for n from 3 to {N}. "
               f"Graphs that differ only in how the vertices are numbered are listed separately: "
               f"{len(objects):,} graphs in all."),
        quantities={
            "n": "the number of vertices",
            "m": "the number of edges",
            "alpha": "the independence number: the size of the largest set of vertices with no edge between any two",
            "maxdeg": "the largest degree of a vertex",
            "mindeg": "the smallest degree of a vertex",
            "leaves": "the number of vertices of degree 1",
            "tri": "the number of triangles",
            "diam": "the diameter: the largest distance between two vertices",
        },
        objects=objects,
    )


WORLDS = {"integers": integers, "tictactoe": tictactoe,
          "integers_rule": integers_rule, "tictactoe_rule": tictactoe_rule,
          "ap_free": ap_free, "routing": routing,
          "permutations": permutations, "graphs": graphs}
