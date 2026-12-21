"""Checks that need no model call. Run: python3 lab/test_lab.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claims import ClaimError, extract_claims, parse_claim  # noqa: E402
from prompts import MECHANISMS, build_prompt  # noqa: E402
from score import envelope, judge  # noqa: E402
from worlds import integers, tictactoe  # noqa: E402


def test_integer_table():
    """Reproduce the hand-checked table from decision 1."""
    w = integers(20000)
    texts = {
        "n": "d <= n",
        "sqrt": "d <= 2*sqrt(n)",
        "pow": "d <= 2**bigomega",
        "amgm": "d <= (bigomega/omega+1)**omega",
        "spf": "d <= n/spf + 1",
        "false": "d <= bigomega + 1",
        "gpf": "d <= n/gpf + omega",
        "gpfpow": "d <= 2*gpf**(bigomega-1)",
    }
    judged = {k: judge(t, w, "d", "<=") for k, t in texts.items()}
    assert judged["false"][0]["status"] == "false"
    assert judged["false"][0]["counterexample"] == "n=6", judged["false"][0]
    true = {k: v for k, (j, v) in judged.items() if j["status"] == "true"}
    assert len(true) == 7
    share = {}
    for k in true:
        env = envelope([v for kk, v in true.items() if kk != k], "<=")
        j, _ = judge(texts[k], w, "d", "<=", refs={"others": env})
        share[k] = j["tighter_others"]
    assert round(share["amgm"], 3) == 0.359, share
    assert round(share["gpf"], 3) == 0.033, share
    assert all(share[k] == 0 for k in ("n", "sqrt", "pow", "spf", "gpfpow")), share
    print("integer table reproduced:", {k: round(v, 3) for k, v in share.items()})


def test_parser_guards():
    w = integers(200)
    q = w.quantities
    bad = [
        "d <= d",                         # target in its own bound
        "d <= n + d/2",
        "d <= foo",                       # unknown name
        "d <= n.real",                    # attribute access
        "d <= __import__('os').getcwd()",
        "d <= [n][0]",                    # subscripts
        "d <= exp(n)",                    # function not on the list
        "d <= n if n else 1",
        "d >= 1",                         # wrong direction when op is fixed
        "n <= d",                         # wrong left side
        "d <= " + "+".join(["n"] * 14),   # 27 symbols
        "d <= (lambda: n)()",
    ]
    for text in bad:
        try:
            parse_claim(text, "d", q, "<=")
        except ClaimError:
            continue
        raise AssertionError(f"accepted: {text}")
    ok = ["d ≤ 2·sqrt(n)", "`d <= 2^bigomega`", "d <= min(n, 2**bigomega).", "d <= -(-n)"]
    for text in ok:
        parse_claim(text, "d", q, "<=")
    j, _ = judge("d <= sqrt(omega - 2)", w, "d", "<=")
    assert j["status"] == "undefined", j
    j, _ = judge("d <= n / (omega - 1)", w, "d", "<=")
    assert j["status"] == "undefined", j
    j, _ = judge("d <= 9**9**9", w, "d", "<=")       # overflows to infinity: true, and useless
    assert j["status"] == "true", j
    print("parser guards hold")


def test_tictactoe_world():
    w = tictactoe()
    # Known counts: 765 positions up to symmetry, 138 of them finished.
    assert len(w.objects) + w.n_terminal == 765, (len(w.objects), w.n_terminal)
    assert w.n_terminal == 138, w.n_terminal
    empty = next(o for o in w.objects if o["e"] == 9)
    assert empty["good"] == 9 and empty["wins"] == 0 and empty["open_mine"] == 8
    for o in w.objects:
        assert 1 <= o["good"] <= o["e"]
        assert o["mine"] + o["theirs"] + o["e"] == 9
        if o["wins"] > 0:
            assert o["good"] == o["wins"] or o["good"] >= o["wins"]
    print(f"tic-tac-toe world: {len(w.objects)} live positions, {w.n_terminal} finished")


def test_prompt_and_extraction():
    w = tictactoe()
    p = build_prompt(w, "good", "<=", 3, "plain")
    assert "CLAIM:" in p and "good <=" not in p.replace("`good <= EXPRESSION`", "")
    for name, text in MECHANISMS.items():
        for word in ("divisor", "tic-tac-toe", "bound", "good", "integer"):
            assert word not in text.lower(), (name, word)   # mechanisms say nothing about the task
    reply = "thinking...\nCLAIM: good <= 1\n- **CLAIM:** good <= 2**e\nCLAIM: good <= e - 1\n`CLAIM: good <= 9`\n"
    assert extract_claims(reply, 3) == ["good <= 2**e", "good <= e - 1", "good <= 9`"]
    print("prompt and claim extraction hold")


def test_rule_worlds():
    from score import judge
    from worlds import integers_rule, tictactoe_rule
    w = integers_rule()
    assert "d" not in w.quantities and w.rule
    j, v = judge("IF rad == n", w, "miss", "<=")              # squarefree: d = 2**omega
    assert j["status"] == "true" and v.count(0.0) == 12159
    assert judge("IF bigomega == omega + 2", w, "miss", "<=")[0]["status"] == "false"
    assert judge("IF d == 2", w, "miss", "<=")[0]["status"] == "unparsable"   # hidden quantity
    assert judge("IF __import__('os')", w, "miss", "<=")[0]["status"] == "unparsable"
    assert judge("d <= n", w, "miss", "<=")[0]["status"] == "unparsable"
    assert judge("n == rad", w, "miss", "<=")[1].count(0.0) == 12159       # bare condition, as models write it
    t = tictactoe_rule()
    assert judge("IF good == 1", t, "miss", "<=")[0]["status"] == "unparsable"
    j, v = judge("IF open_mine == 1 and wins == 1", t, "miss", "<=")
    assert j["status"] == "true" and v.count(0.0) == 80
    p = build_prompt(t, "miss", "<=", 3, "plain")
    assert "IF CONDITION" in p and "miss" not in p and "`good`" not in p
    # the bound worlds still refuse comparisons
    assert judge("good <= (e > 3)", tictactoe(), "good", "<=")[0]["status"] == "unparsable"
    print("rule worlds hold")


def test_construct_worlds():
    """Decision 10: construction worlds, checked without model calls."""
    import itertools
    import random
    from construct import judge_ap, judge_route, optimal_length, route_ratio, tour_length
    from worlds import ap_free, routing
    # 3-progression-free sets: the base-3 construction (digits 0 and 1, plus 1) is right
    base3 = [x + 1 for x in range(200) if set(_ternary(x)) <= {"0", "1"} and x + 1 <= 100]
    j, v = judge_ap("N=100: " + ", ".join(map(str, base3)))
    assert j["status"] == "true" and v == [0.0, float(len(base3)), 0.0], (j, v)
    assert judge_ap("N=50: 3, 7, 11")[0]["status"] == "false"
    assert judge_ap("N=50: 1, 2, 51")[0]["status"] == "false"
    assert judge_ap("N=60: 1, 2")[0]["status"] == "unparsable"
    assert judge_ap("N=50: {1, 2, 4, 5}")[0]["status"] == "true"
    # routing: Held-Karp equals brute force; a square is solved exactly by every method
    rnd = random.Random(1)
    for _ in range(5):
        pts = list({(rnd.randint(0, 100), rnd.randint(0, 100)) for _ in range(7)})
        brute = min(tour_length(pts, (0,) + p) for p in itertools.permutations(range(1, len(pts))))
        assert abs(brute - optimal_length(pts)) < 1e-9
    sq = [(0, 0), (10, 0), (10, 10), (0, 10)]
    for m in ("nearest neighbour", "nearest insertion", "farthest insertion"):
        assert abs(route_ratio(m, sq) - 1) < 1e-9
    j, v = judge_route("nearest neighbor; R = 1.0; (0,0) (10,0) (10,10) (0,10)")
    assert j["status"] == "true" and v == [1.0, 0.0, 0.0], (j, v)
    assert judge_route("nearest neighbour; R = 1.2; (0,0) (10,0) (10,10) (0,10)")[0]["status"] == "false"
    assert judge_route("farthest insertion; R >= 1.0; (0,0) (0,0) (1,1) (2,2)")[0]["status"] == "false"
    # the prompts build, and the worlds have three objects
    for w in (ap_free(), routing()):
        assert len(w.objects) == 3
        assert "CLAIM:" in build_prompt(w, None, ">=", 3, "keep_long_shot")


def test_confirm_worlds():
    """The two worlds of the confirming batch: known counts, hand-checked objects, known theorems, a claim table."""
    from worlds import graphs, permutations
    w = permutations()
    assert len(w.objects) == 2 + 6 + 24 + 120 + 720 + 5040
    by = {o["label"]: o for o in w.objects}
    o = by["2143"]
    assert (o["lis"], o["lds"], o["inv"], o["des"], o["cyc"], o["fix"], o["first"], o["last"]) == (2, 2, 2, 2, 2, 0, 2, 3)
    o = by["1234567"]
    assert (o["lis"], o["lds"], o["inv"], o["des"], o["cyc"], o["fix"]) == (7, 1, 0, 0, 7, 7)
    o = by["3412"]
    assert (o["lis"], o["lds"], o["inv"], o["des"], o["cyc"], o["fix"]) == (2, 2, 4, 1, 2, 0)
    for o in w.objects:
        assert o["lis"] * o["lds"] >= o["n"]             # Erdos and Szekeres
        assert o["fix"] <= o["lis"] <= o["n"] - o["des"]
    j, _ = judge("lis <= n - des", w, "lis", "<=")
    assert j["status"] == "true" and round(j["touch_share"], 3) == 0.544, j
    j, _ = judge("lis <= n - des - 1", w, "lis", "<=")
    assert j["status"] == "false" and j["counterexample"] == "12", j
    g = graphs()
    count = {}
    for o in g.objects:
        count[o["n"]] = count.get(o["n"], 0) + 1
    assert count == {3: 4, 4: 38, 5: 728, 6: 26704}, count   # connected labelled graphs, a known sequence
    by = {o["label"]: o for o in g.objects}
    o = by["n=3 edges 12 23"]                                # a path on three vertices
    assert (o["m"], o["alpha"], o["maxdeg"], o["mindeg"], o["leaves"], o["tri"], o["diam"]) == (2, 2, 2, 1, 2, 0, 2)
    o = by["n=4 edges 12 13 14 23 24 34"]                    # the complete graph on four vertices
    assert (o["m"], o["alpha"], o["maxdeg"], o["mindeg"], o["leaves"], o["tri"], o["diam"]) == (6, 1, 3, 3, 0, 4, 1)
    o = by["n=5 edges 12 15 23 34 45"]                       # a cycle on five vertices
    assert (o["m"], o["alpha"], o["maxdeg"], o["mindeg"], o["leaves"], o["tri"], o["diam"]) == (5, 2, 2, 2, 0, 0, 2)
    for o in g.objects:
        assert o["n"] / (o["maxdeg"] + 1) <= o["alpha"] <= o["n"] - o["mindeg"]
        assert o["m"] >= o["n"] - 1                # connected
    j, _ = judge("alpha <= n - m / maxdeg", g, "alpha", "<=")
    assert j["status"] == "true", j
    j, _ = judge("alpha <= n - maxdeg", g, "alpha", "<=")
    assert j["status"] == "false" and j["counterexample"] == "n=3 edges 12 13", j
    for world, target in ((w, "lis"), (g, "alpha")):
        p = build_prompt(world, target, "<=", 3, "plain")
        assert "CLAIM:" in p and f"`{target} <= EXPRESSION`" in p
    print(f"confirming worlds: {len(w.objects)} permutations, {len(g.objects)} graphs")


def _ternary(x):
    d = ""
    while x:
        d = str(x % 3) + d
        x //= 3
    return d or "0"


if __name__ == "__main__":
    test_rule_worlds()
    test_construct_worlds()
    test_parser_guards()
    test_tictactoe_world()
    test_prompt_and_extraction()
    test_integer_table()
    test_confirm_worlds()
    print("all checks passed")
