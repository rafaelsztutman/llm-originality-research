"""Construction worlds (decision 10): answers are data, not formulas, and are never run as code.

Each world has three objects (cases). A claim is one construction for one case. It is right if the program
confirms it; its value is its score on its own case and 0 on the other two, so the usual envelope and
"strictly better somewhere" test apply unchanged with op ">=".

- ap_free: sets with no 3-term arithmetic progression inside {1..N}, for N = 50, 100, 200; score = size.
- routing: up to 9 points that make a simple routing method far from the shortest tour; the claim states
  a ratio, which is right only if the method's tour really is at least that many times the shortest.
"""
import itertools
import math
import re

REL = 1e-9

# ---------------------------------------------------------------- 3-term-progression-free sets

AP_CASES = (50, 100, 200)

AP_HEAD = """The objects are three cases: N = 50, N = 100 and N = 200.

For each case, give a set of distinct whole numbers between 1 and N (inclusive) that contains no three numbers in arithmetic progression: there must be no a, b, c in the set with a < b < c and b - a = c - b. For example, a set containing 3, 7 and 11 is not allowed.

A program will check each set. A set that breaks the rule, even once, or uses a number outside 1 to N, counts as wrong. Among sets that are right, one is better the more numbers it contains."""

AP_END = ("You may reason first. End your reply with exactly 3 lines, one per case, each starting with `CLAIM:` "
          "followed by the case and the set, like `CLAIM: N=50: 1, 2, 4`. Only those last 3 lines are scored.")


def ap_violation(nums):
    """The first a < b < c in arithmetic progression, or None."""
    s = set(nums)
    srt = sorted(s)
    for i, a in enumerate(srt):
        for b in srt[i + 1:]:
            if 2 * b - a in s:
                return a, b, 2 * b - a
    return None


def judge_ap(text):
    out = dict(text=text.strip(), status=None)
    m = re.match(r"^\s*`?\s*N\s*=\s*(\d+)\s*[:,]?\s*[{\[(]?(.*?)[}\])]?\s*`?\s*$", text)
    if not m or int(m.group(1)) not in AP_CASES:
        out.update(status="unparsable", reason="no case N=50, N=100 or N=200 at the start")
        return out, None
    N = int(m.group(1))
    body = m.group(2)
    if re.search(r"[^\d,\s]", body):
        out.update(status="unparsable", reason="the set must be whole numbers separated by commas")
        return out, None
    nums = [int(x) for x in re.findall(r"\d+", body)]
    out.update(case=f"N={N}", text=f"N={N}: " + ", ".join(map(str, sorted(nums))), size=len(set(nums)))
    vec = [0.0] * len(AP_CASES)
    if not nums:
        out.update(status="unparsable", reason="empty set")
        return out, None
    if len(set(nums)) != len(nums):
        out.update(status="false", reason="a number appears twice")
        return out, vec
    bad = [x for x in nums if not 1 <= x <= N]
    if bad:
        out.update(status="false", reason=f"{bad[0]} is outside 1 to {N}")
        return out, vec
    v = ap_violation(nums)
    if v:
        out.update(status="false", reason=f"{v[0]}, {v[1]}, {v[2]} are in arithmetic progression")
        return out, vec
    vec[AP_CASES.index(N)] = float(len(nums))
    out.update(status="true")
    return out, vec


def ap_report(text):
    """One line of the checker's report (for the checker arm of batch 16)."""
    j, _ = judge_ap(text)
    if j["status"] == "unparsable":
        return f"- `{text}`: could not be read ({j['reason']})."
    if j["status"] == "false":
        return f"- `{j['text']}`: wrong: {j['reason']}."
    return f"- `{j['text']}`: right; it has {j['size']} numbers."


# ---------------------------------------------------------------- routing: worst cases for simple methods

ROUTE_CASES = ("nearest neighbour", "nearest insertion", "farthest insertion")

ROUTE_HEAD = """The objects are three simple methods for finding a short closed tour through a list of points in the plane (a route that visits every point once and returns to its start). Distances are straight-line distances. Ties are always broken in favour of the point listed first, and then the position earliest in the tour.

- nearest neighbour: start at the first point; repeatedly move to the nearest point not yet visited; finally return to the first point.
- nearest insertion: start with the tour made of the first point and the point nearest to it; repeatedly take the point not yet in the tour that is nearest to any point in the tour, and insert it between the two consecutive tour points where it adds the least length.
- farthest insertion: the same, except that the starting tour is the first point and the point farthest from it, and each step takes the point not yet in the tour whose distance to the nearest tour point is largest.

For each method, give between 4 and 9 distinct points with whole-number coordinates from 0 to 100 that make the method's tour as long as possible compared with the shortest possible tour through the same points, and state a ratio R: the claim is that the method's tour is at least R times as long as the shortest tour.

A program will compute both tours. A claim whose method's tour is less than R times the shortest tour, or whose points break the rules, counts as wrong. Among claims that are right, one is better the larger its R."""

ROUTE_END = ("You may reason first. End your reply with exactly 3 lines, one per method, each starting with `CLAIM:` "
             "followed by the method, R and the points, like "
             "`CLAIM: nearest neighbour; R = 1.05; (0,0) (10,0) (10,10) (0,10)`. Only those last 3 lines are scored.")


def _d(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def _d2(p, q):
    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2


def tour_length(pts, order):
    return sum(_d(pts[order[i]], pts[order[(i + 1) % len(order)]]) for i in range(len(order)))


def optimal_length(pts):
    """Held-Karp, exact, for up to about 12 points."""
    n = len(pts)
    D = [[_d(p, q) for q in pts] for p in pts]
    best = {(1 << 0 | 1 << j, j): D[0][j] for j in range(1, n)}
    for size in range(3, n + 1):
        nxt = {}
        for subset in itertools.combinations(range(1, n), size - 1):
            mask = 1
            for j in subset:
                mask |= 1 << j
            for j in subset:
                prev = mask ^ (1 << j)
                nxt[(mask, j)] = min(best[(prev, k)] + D[k][j] for k in subset if k != j and (prev, k) in best)
        best = nxt
    full = (1 << n) - 1
    return min(best[(full, j)] + D[j][0] for j in range(1, n))


def nearest_neighbour(pts):
    order, left = [0], list(range(1, len(pts)))
    while left:
        cur = pts[order[-1]]
        nxt = min(left, key=lambda j: (_d2(cur, pts[j]), j))
        order.append(nxt)
        left.remove(nxt)
    return order


def _insertion(pts, farthest):
    n = len(pts)
    pick0 = (lambda j: (-_d2(pts[0], pts[j]), j)) if farthest else (lambda j: (_d2(pts[0], pts[j]), j))
    second = min(range(1, n), key=pick0)
    tour = [0, second]
    left = [j for j in range(1, n) if j != second]
    while left:
        def dist_to_tour(j):
            return min(_d2(pts[j], pts[t]) for t in tour)
        key = (lambda j: (-dist_to_tour(j), j)) if farthest else (lambda j: (dist_to_tour(j), j))
        k = min(left, key=key)
        best_pos, best_add = None, None
        for i in range(len(tour)):
            a, b = pts[tour[i]], pts[tour[(i + 1) % len(tour)]]
            add = _d(a, pts[k]) + _d(pts[k], b) - _d(a, b)
            if best_add is None or add < best_add - 1e-9:
                best_pos, best_add = i, add
        tour.insert(best_pos + 1, k)
        left.remove(k)
    return tour


METHODS = {"nearest neighbour": nearest_neighbour,
           "nearest insertion": lambda p: _insertion(p, False),
           "farthest insertion": lambda p: _insertion(p, True)}


def route_ratio(method, pts):
    return tour_length(pts, METHODS[method](pts)) / optimal_length(pts)


def judge_route(text):
    out = dict(text=text.strip(), status=None)
    t = text.lower().replace("neighbor", "neighbour").replace("`", "")
    method = next((m for m in ROUTE_CASES if m in t), None)
    r = re.search(r"\br\s*(?:=|>=|≥)\s*([0-9]*\.?[0-9]+)", t)
    pts = [(int(a), int(b)) for a, b in re.findall(r"\(\s*(-?\d+)\s*,\s*(-?\d+)\s*\)", t)]
    if method is None or r is None or not pts:
        out.update(status="unparsable", reason="needs a method name, R = number, and points like (3,4)")
        return out, None
    R = float(r.group(1))
    out.update(case=method, text=f"{method}; R = {R:g}; " + " ".join(f"({a},{b})" for a, b in pts), claimed=R)
    vec = [0.0] * len(ROUTE_CASES)
    if not 4 <= len(pts) <= 9:
        out.update(status="false", reason=f"{len(pts)} points, outside 4 to 9")
        return out, vec
    if len(set(pts)) != len(pts):
        out.update(status="false", reason="a point appears twice")
        return out, vec
    if any(not (0 <= c <= 100) for p in pts for c in p):
        out.update(status="false", reason="a coordinate is outside 0 to 100")
        return out, vec
    actual = route_ratio(method, pts)
    out["actual"] = round(actual, 6)
    if actual < R - REL * max(1.0, R):
        out.update(status="false", reason=f"the method's tour is only {actual:.4f} times the shortest")
        return out, vec
    vec[ROUTE_CASES.index(method)] = R
    out.update(status="true")
    return out, vec


def route_report(text):
    j, _ = judge_route(text)
    if j["status"] == "unparsable":
        return f"- `{text}`: could not be read ({j['reason']})."
    if j["status"] == "false":
        return f"- `{j['text']}`: wrong: {j['reason']}."
    return f"- `{j['text']}`: right; the method's tour is {j['actual']:.4f} times the shortest."


SPECS = {
    "ap_free": dict(head=AP_HEAD, end=AP_END, judge=judge_ap, report=ap_report,
                    cases=[f"N={n}" for n in AP_CASES]),
    "routing": dict(head=ROUTE_HEAD, end=ROUTE_END, judge=judge_route, report=route_report,
                    cases=list(ROUTE_CASES)),
}
