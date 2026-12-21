"""Four analyses of the third study's records, made after the fact (study3-plan.md). None is a planned test. No model
call is made and no record is written; the scoring functions are those of lab/study3.py and the checkers those of
lab/families.py.

  python3 -B lab/study3extra.py repeat           # answers that repeat a shown draft, beside replies that saw none
  python3 -B lab/study3extra.py kinds            # what the original replies are, and how many different ones
  python3 -B lab/study3extra.py best2            # the best of two plain replies at effort high, beside one reply
  python3 -B lab/study3extra.py heldout          # scored against only the plain replies the arm did not see
  python3 -B lab/study3extra.py all [--json PATH]   # the scorers' figures reproduced first, then the four
  python3 -B lab/study3extra.py test             # synthetic values, no records read, no model call

Records: the batch and follow-up A, with the records the scorers keep (study3.load: the usable reply if there is
one, or else the last run). Opus is read on its 3 reported tasks, as `study3report.py score --model opus --drop
snake` read it. Follow-up B (2 refused calls of 12, not scored) is not used. A refused call is wrong in every case.
"""
import argparse
import itertools
import json
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import families as F  # noqa: E402
import study3 as S  # noqa: E402
import study3follow as U  # noqa: E402  (sets the follow-up's path in study3.PATH)
import study3report as P  # noqa: E402

ARMS = ("plain", "plain_high", "keep", "beat", "both", "beat_high")
DRAFT_ARMS = ("beat", "both", "beat_high")
NAMES = U.NAMES
FLOAT_TOL = 1e-6      # points have up to six decimals: a value this close to the best known reaches it
ROUND = 9             # float values are told apart at nine decimals (the checkers' EPS is 1e-9)
STORED = {"sonnet": "study3-score-sonnet.json", "opus": "study3-score-opus.json", "beat_high": "study3-follow-score.json"}


def results_dir():
    return os.path.dirname(S.PATH["batch"])


def of(x, y):
    return f"{x} of {y}"


# ------------------------------------------------------------------ the records

def load_data():
    """Every call of the batch on the reported tasks, and follow-up A, with its kept record, values and answers."""
    done = dict(S.load("batch"), **S.load("follow"))
    by = S.tasks_by_model()
    tasks = {"sonnet": by["sonnet"], "opus": [t for t in by["opus"] if t in U.OPUS_TASKS]}
    calls = S.spec_batch(tasks) + [c for c in U.spec() if c["arm"] == "beat_high"]
    miss = P.missing(S.spec_batch(tasks), S.load("batch"), S.attempts("batch")) + \
        P.missing([c for c in U.spec() if c["arm"] == "beat_high"], S.load("follow"), S.attempts("follow"))
    if miss or any(c["id"] not in done for c in calls):
        sys.exit(f"the records are not complete ({len(miss)} calls missing); nothing is analysed")
    cells = {}
    for c in sorted(calls, key=lambda c: c["sample"]):
        cells.setdefault((c["model"], c["task"]), {}).setdefault(c["arm"], []).append(c)
    vals = {c["id"]: P.judged(done[c["id"]], c["task"]) for c in calls}
    cons = {c["id"]: constructions(done[c["id"]], c["task"]) for c in calls}
    for c in calls:     # an answer is kept exactly where the scorer has a value
        assert all((vals[c["id"]][k] is None) == (cons[c["id"]][k] is None) for k in vals[c["id"]]), c["id"]
    return dict(done=done, tasks=tasks, cells=cells, vals=vals, cons=cons)


def models(D):
    return [m for m in S.MODELS if D["tasks"][m]]


def arms_of(D, model):
    t = D["tasks"][model][0]
    return [a for a in ARMS if a in D["cells"][(model, t)]]


def plain_by_sample(D, model, task):
    return {c["sample"]: D["vals"][c["id"]] for c in D["cells"][(model, task)]["plain"]}


def draft_samples(D, c):
    return sorted(D["done"][i]["sample"] for i in D["done"][c["id"]]["prior_ids"])


# ------------------------------------------------------------------ the constructions, normalised

def _body(task, text):
    """The claim's body as the checker reads it (the label split off)."""
    if task == "worst":
        t = text.strip().strip("`").lower().replace("heapsort", "heap sort").replace("mergesort", "merge sort") \
            .replace("shellsort", "shell sort")
        name = next(c for c in F.WORST_CASES if t.startswith(c))
        return t[len(name):].lstrip(" :;")
    pattern = {"addchain": r"(?:n\s*=\s*)?(\d+)", "snake": r"d\s*=\s*(\d+)", "divchain": r"N\s*=\s*(\d+)",
               "sidon": r"N\s*=\s*(\d+)"}.get(task, r"n\s*=\s*(\d+)")
    return F._case(text, pattern)[1]


def normal(task, text):
    """A right answer, with what the checker ignores taken out: the order of a set, of the squares of one colour
    and which colour is which (queens), the direction of a path (snake, divchain). Points are rounded to six
    decimals. No symmetry of the board, square or cube is taken out."""
    body = _body(task, text)
    if task == "queens":
        m = re.match(r"^\s*W(?:hite)?\s*:?\s*(.*?)\s*[;|]?\s*B(?:lack)?\s*:?\s*(.*)$", body, flags=re.S | re.I)
        return tuple(sorted(tuple(sorted(F._squares(g))) for g in m.groups()))
    if task in ("spread", "heilbronn"):
        return tuple(sorted((round(x, 6), round(y, 6)) for x, y in F._points(body)))
    if task == "addchain":
        return tuple(sorted(set(F._ints(body))))
    if task == "worst":
        return tuple(F._ints(body))
    if task == "snake":
        w = tuple(re.findall(r"[01]+", body))
        return min(w, w[::-1])
    if task == "divchain":
        s = tuple(int(x) for x in re.findall(r"\d+", body))
        return min(s, s[::-1])
    return body


def constructions(r, task):
    """Per case the normalised right answer the scorer counts (the first claim for the case), or None."""
    cases = F.TASKS[task]["cases"]
    if r is None or not S.usable(r):
        return {c: None for c in cases}
    text = r["reply"]["result"]
    _, verdicts = F.judge_reply(task, text)
    out = {}
    for claim, v in zip(F.claims(text), verdicts):       # the same loop as families.judge_reply
        if v["case"] in cases and v["case"] not in out:
            out[v["case"]] = normal(task, claim) if v["status"] == "true" else None
    return {c: out.get(c) for c in cases}


# ------------------------------------------------------------------ small pieces, on values only

def same(a, b):
    return a is not None and b is not None and abs(a - b) <= F.EPS


def tol(task, case):
    return FLOAT_TOL if isinstance(F.TASKS[task]["best"][case], float) else F.EPS


def standing(task, case, v):
    """'above' the best known, at the 'best' known, or 'short' of it."""
    t = F.TASKS[task]
    d = t["sense"] * (v - t["best"][case])
    return "above" if d > tol(task, case) else "best" if d >= -tol(task, case) else "short"


def key(v):
    return None if v is None else round(v, ROUND) if isinstance(v, float) else v


def vtuple(task, v):
    return tuple(key(v[c]) for c in F.TASKS[task]["cases"])


def scored(task, v, pool):
    """The study's three measures for one reply against a pool of plain replies (study3.py's functions)."""
    return dict(original=S.original(task, v, pool), gap=S.gap_closed(task, v, pool), beats=S.superiority(task, v, pool))


def repeats(task, v, drafts):
    """Cases with a right answer, those equal to a right answer of a draft in the same case, those at or below the
    best known; `every`: right in every case and each a repeat; `one`: one draft equal in every case."""
    cases = F.TASKS[task]["cases"]
    right = [c for c in cases if v.get(c) is not None]
    rep = [c for c in right if any(same(v[c], d.get(c)) for d in drafts)]
    best = [c for c in rep if standing(task, c, v[c]) != "short"]
    return dict(right=len(right), repeated=len(rep), at_best=len(best), below=len(rep) - len(best),
                every=int(len(right) == len(cases) and len(rep) == len(right)),
                one=int(any(all(same(v[c], d.get(c)) for c in cases) for d in drafts)), n=1)


def add(acc, r):
    for k, x in r.items():
        acc[k] = acc.get(k, 0) + x
    return acc


def original_cases(task, v, pool):
    """The cases where the reply's right answer is strictly better than every right answer in the pool."""
    t = F.TASKS[task]
    return [c for c in t["cases"] if v.get(c) is not None and all(
        t["sense"] * (v[c] - p[c]) > F.EPS for p in pool if p.get(c) is not None)]


def kind(task, v, pool):
    """'above' if a case that makes the reply original is above the best known, else 'best' if one reaches it,
    else 'short'; None if the reply is not original."""
    st = [standing(task, c, v[c]) for c in original_cases(task, v, pool)]
    return None if not st else "above" if "above" in st else "best" if "best" in st else "short"


def pairs(task, singles):
    """singles: per reply (scored, tokens, cost). Per unordered pair: at least one original, the larger gap closed,
    and the summed tokens and cost."""
    out = []
    for a, b in itertools.combinations(singles, 2):
        g = [x[0]["gap"] for x in (a, b) if x[0]["gap"] is not None]
        out.append(dict(original=a[0]["original"] or b[0]["original"], gap=max(g) if g else None,
                        tokens=a[1] + b[1], cost=a[2] + b[2]))
    return out


def held_plain(task, held):
    """Each of the held-out plain replies scored against the others."""
    return [scored(task, held[i], held[:i] + held[i + 1:]) for i in range(len(held))]


def mean(xs):
    return P._mean(xs)


# ------------------------------------------------------------------ 0. the scorers' figures, reproduced

def reproduce(D):
    """Original, gap closed and beats a plain reply per task, model and arm, with plain against the other 7; T2 and
    the follow-up's T3; and every figure compared with the stored scorer files."""
    out, diffs = {}, []
    for model in models(D):
        ts, arms = D["tasks"][model], arms_of(D, model)
        figs = {}
        for t in ts:
            pv = plain_by_sample(D, model, t)
            full = [pv[s] for s in sorted(pv)]
            for a in arms:
                cs = D["cells"][(model, t)][a]
                sc = [scored(t, D["vals"][c["id"]], [pv[s] for s in sorted(pv) if s != c["sample"]] if a == "plain"
                      else full) for c in cs]
                figs.setdefault(t, {})[a] = dict(n=len(sc), n_original=sum(x["original"] for x in sc),
                                                 **{m: mean([x[m] for x in sc]) for m in P.METRICS})
        rows = {a: dict(count=of(sum(figs[t][a]["n_original"] for t in ts), sum(figs[t][a]["n"] for t in ts)),
                        **{m: mean([figs[t][a][m] for t in ts]) for m in P.METRICS}) for a in arms}
        fam = {t: F.TASKS[t]["family"] for t in ts}
        tests = {}
        if model == "sonnet":
            tests["T2"] = P.compare({t: figs[t]["beat"]["original"] - figs[t]["plain"]["original"] for t in ts}, fam)
            tests["T3"] = P.compare({t: figs[t]["beat_high"]["original"] - figs[t]["plain_high"]["original"]
                                     for t in ts}, fam)
        # the stored files
        for name in (model, "beat_high") if model == "sonnet" else (model,):
            path = os.path.join(results_dir(), STORED[name])
            if not os.path.exists(path):
                diffs.append((name, "file missing", None))
                continue
            st = json.load(open(path))[name]["figures"]
            for t in ts:
                for a in arms:
                    if a not in st.get(t, {}):
                        continue
                    for m in P.METRICS if name != "beat_high" else ("original", "gap"):
                        x, y = figs[t][a][m], st[t][a][m]
                        diffs.append((f"{name} {t} {a} {m}", x, y))
        out[model] = dict(tasks=ts, arms=arms, figures=figs, rows=rows, tests=tests)
    bad = [d for d in diffs if d[1] == "file missing" or (d[1] is None) != (d[2] is None)
           or (d[1] is not None and d[2] is not None and abs(d[1] - d[2]) > 1e-9)]
    out["stored"] = dict(compared=len(diffs), differ=[list(d) for d in bad])
    return out


def print_reproduce(res):
    print("===== 0. the scorers' figures, reproduced from the records with this program's loading")
    for model in (m for m in S.MODELS if m in res):
        r = res[model]
        print(f"{model}: {len(r['tasks'])} tasks ({', '.join(r['tasks'])}); mean over tasks")
        P.show(["arm", "original", "share", "gap closed", "beats plain"],
               [[NAMES[a], r["rows"][a]["count"], r["rows"][a]["original"], r["rows"][a]["gap"],
                 r["rows"][a]["beats"]] for a in r["arms"]])
        for name, x in r["tests"].items():
            print(f"  {name}: mean difference {P.fmt(x['mean'])} over {x['n']} tasks, p = {P.fmt(x['p'], 4)}")
    s = res["stored"]
    print(f"stored scorer files: {s['compared']} figures compared; "
          + ("all equal (to 1e-9)" if not s["differ"] else f"{len(s['differ'])} differ: {s['differ'][:6]}"))


# ------------------------------------------------------------------ 1. answers that repeat a shown draft

def repeat(D):
    out = {}
    for model in models(D):
        for arm in (a for a in DRAFT_ARMS if a in arms_of(D, model)):
            row = dict(arm={}, other_plain={}, high={}, per_task={})
            for t in D["tasks"][model]:
                cell = D["cells"][(model, t)]
                plain = {c["sample"]: c for c in cell["plain"]}
                high = {c["sample"]: c for c in cell["plain_high"]}
                tr = dict(arm={}, other_plain={}, high={}, refused=0)
                for c in cell[arm]:
                    if not S.usable(D["done"][c["id"]]):
                        tr["refused"] += 1
                        continue
                    ds = draft_samples(D, c)
                    drafts = [D["vals"][plain[s]["id"]] for s in ds]
                    add(tr["arm"], repeats(t, D["vals"][c["id"]], drafts))
                    for s in sorted(plain):
                        if s not in ds:
                            add(tr["other_plain"], repeats(t, D["vals"][plain[s]["id"]], drafts))
                    add(tr["high"], repeats(t, D["vals"][high[c["sample"]]["id"]], drafts))
                row["per_task"][t] = tr
                for k in ("arm", "other_plain", "high"):
                    add(row[k], tr[k])
            row["refused"] = sum(x["refused"] for x in row["per_task"].values())
            out[f"{model} {arm}"] = row
    return out


def _rate(x):
    return x["repeated"] / x["right"] if x.get("right") else None


def print_repeat(res):
    print("\n===== 1. answers that repeat a shown draft (after the fact; usable replies only)")
    print("A case repeats if the reply's right answer has the same value (to 1e-9) as a right answer for that case in "
          "one of the reply's three drafts. 'at best': the repeated value is the best known; 'every case': right in "
          "all 3 cases and each a repeat; 'one draft': one draft equal in all 3 cases. Beside it, for the same draft "
          "sets: the 5 plain replies that were not among the drafts, and the plain reply at effort high with the same "
          "sample number (neither saw the drafts).")
    rows = []
    for name, r in res.items():
        a, o, h = r["arm"], r["other_plain"], r["high"]
        model, arm = name.split()
        rows.append([model, NAMES[arm], of(a["n"], a["n"] + r["refused"]), of(a["repeated"], a["right"]), _rate(a),
                     a["at_best"], a["below"], of(a["every"], a["n"]), of(a["one"], a["n"]),
                     of(o["repeated"], o["right"]), _rate(o), of(h["repeated"], h["right"]), _rate(h)])
    P.show(["model", "arm", "replies", "cases repeated", "rate", "at best", "below best", "every case", "one draft",
            "other plain", "rate", "plain high", "rate"], rows)
    print("per task")
    rows = []
    for name, r in res.items():
        model, arm = name.split()
        for t, x in r["per_task"].items():
            a, o, h = x["arm"], x["other_plain"], x["high"]
            rows.append([model, t, NAMES[arm], of(a.get("repeated", 0), a.get("right", 0)), a.get("at_best", 0),
                         a.get("below", 0), of(a.get("every", 0), a.get("n", 0)), of(a.get("one", 0), a.get("n", 0)),
                         of(o.get("repeated", 0), o.get("right", 0)), of(h.get("repeated", 0), h.get("right", 0))])
    P.show(["model", "task", "arm", "cases repeated", "at best", "below best", "every case", "one draft",
            "other plain", "plain high"], rows)


# ------------------------------------------------------------------ 2. what the original replies are

def kinds(D):
    out = {}
    for model in models(D):
        for t in D["tasks"][model]:
            pv = plain_by_sample(D, model, t)
            for a in arms_of(D, model):
                cs = D["cells"][(model, t)][a]
                origs = []
                for c in cs:
                    v = D["vals"][c["id"]]
                    pool = [pv[s] for s in sorted(pv) if not (a == "plain" and s == c["sample"])]
                    k = kind(t, v, pool)
                    if k:
                        origs.append(dict(id=c["id"], kind=k, values=vtuple(t, v),
                                          cases=[(x, key(v[x])) for x in original_cases(t, v, pool)],
                                          construction=tuple(D["cons"][c["id"]][x] for x in F.TASKS[t]["cases"])))
                tally = {}
                for o in origs:
                    tally[o["values"]] = tally.get(o["values"], 0) + 1
                out[f"{model} {t} {a}"] = dict(
                    model=model, task=t, arm=a, n=len(cs), original=len(origs),
                    best=sum(o["kind"] == "best" for o in origs), short=sum(o["kind"] == "short" for o in origs),
                    above=sum(o["kind"] == "above" for o in origs),
                    by_values=len({o["values"] for o in origs}), by_construction=len({o["construction"] for o in origs}),
                    by_values_4dp=len({tuple(round(x, 4) if isinstance(x, float) else x for x in o["values"])
                                       for o in origs}),
                    tuples=sorted(tally.items(), key=lambda kv: -kv[1]),
                    case_sets=sorted({tuple(o["cases"]) for o in origs}))
    out["observations"] = observations(out)
    return out


def observations(res):
    """The three things a reviewer saw, checked."""
    get = lambda k: res.get(k) or {}
    add_tuples = {tp for k, r in res.items() if k.startswith("sonnet addchain ") for tp, _ in r["tuples"]}
    add_n = sum(r["original"] for k, r in res.items() if k.startswith("sonnet addchain "))
    w = get("sonnet worst beat_high")
    div = [r for k, r in res.items() if k.startswith("opus divchain ")]
    div_cases = {cs for r in div for cs in r["case_sets"]}
    div_arms = {cs for r in div if r["arm"] != "plain" for cs in r["case_sets"]}
    return {
        "Sonnet addchain: every original reply gives 11, 13, 14": dict(
            holds=add_tuples == {(11, 13, 14)}, value_tuples=sorted(add_tuples), originals=add_n),
        "Sonnet worst: all 4 beat_high replies the same (32, 37, 21)": dict(
            holds=w.get("tuples") == [((32, 37, 21), 4)], tuples=w.get("tuples"), constructions=w.get("by_construction")),
        "Opus divchain: every original reply is the same step (77)": dict(
            holds=div_cases == {(("N=100", 77),)}, original_case_sets=sorted(div_cases),
            originals=sum(r["original"] for r in div), holds_without_plain=div_arms == {(("N=100", 77),)},
            originals_without_plain=sum(r["original"] for r in div if r["arm"] != "plain")),
    }


def _tuple_text(tp):
    return "(" + ", ".join("-" if x is None else f"{x:.6f}" if isinstance(x, float) else str(x) for x in tp) + ")"


def print_kinds(res):
    print("\n===== 2. what the original replies are (after the fact; original by the study's rule)")
    print("Kind, by the cases that make the reply original: 'best' if one of them reaches the best known (to 1e-6 "
          "for points, exactly otherwise), 'short' if all are short of it, 'above' if one is above it. Different "
          "answers are counted by the tuple of the three case values (floats to 9 decimals; a wrong case is '-') and "
          "by the constructions (the checker's order taken out: a set's order, which colour is which in queens, a "
          "path's direction in snake and divchain; points to 6 decimals; no symmetry of the board or square taken "
          "out). The value tuples are listed with how many replies give each.")
    rows = []
    for k, r in res.items():
        if k == "observations":
            continue
        rows.append([r["model"], r["task"], NAMES[r["arm"]], of(r["original"], r["n"]), r["best"], r["short"],
                     r["above"], r["by_values"], r["by_values_4dp"], r["by_construction"],
                     "; ".join(f"{_tuple_text(tp)} x{n}" for tp, n in r["tuples"])])
    print("'values 4dp' is the same count with float values rounded to 4 decimals, for reading only.")
    P.show(["model", "task", "arm", "original", "best", "short", "above", "values", "values 4dp", "constr.",
            "value tuples"], rows)
    tot = {}
    for k, r in res.items():
        if k != "observations":
            add(tot.setdefault((r["model"], r["arm"]), {}), dict(n=r["n"], original=r["original"], best=r["best"],
                                                                short=r["short"], above=r["above"]))
    print("summed over tasks")
    P.show(["model", "arm", "original", "best", "short", "above"],
           [[m, NAMES[a], of(x["original"], x["n"]), x["best"], x["short"], x["above"]] for (m, a), x in tot.items()])
    print("the reviewer's observations, checked")
    for name, o in res["observations"].items():
        print(f"  {name}: {'holds' if o['holds'] else 'does not hold'}; "
              + ", ".join(f"{k} {v}" for k, v in o.items() if k != "holds"))


# ------------------------------------------------------------------ 3. the best of two plain replies at effort high

def best2(D):
    out = {}
    for model in models(D):
        ts = D["tasks"][model]
        per = {}
        for t in ts:
            cell, pv = D["cells"][(model, t)], plain_by_sample(D, model, t)
            full = [pv[s] for s in sorted(pv)]
            hs = cell["plain_high"]
            singles = [(scored(t, D["vals"][c["id"]], full), S.out_tokens(D["done"][c["id"]]),
                        S.cost([D["done"][c["id"]]])) for c in hs]
            ps = pairs(t, singles)
            row = {"best of two high": dict(original=mean([float(p["original"]) for p in ps]),
                                            n=of(sum(p["original"] for p in ps), len(ps)),
                                            gap=mean([p["gap"] for p in ps]), tokens=mean([p["tokens"] for p in ps]),
                                            cost=mean([p["cost"] for p in ps]))}
            for a in ("plain_high", "beat", "both", "beat_high"):
                if a not in cell:
                    continue
                sc = [scored(t, D["vals"][c["id"]], full) for c in cell[a]]
                co = P.costs(cell[a], D["done"])
                d = a != "plain_high"
                row[a] = dict(original=mean([float(x["original"]) for x in sc]),
                              n=of(sum(x["original"] for x in sc), len(sc)), gap=mean([x["gap"] for x in sc]),
                              tokens=co["tokens_d" if d else "tokens"], cost=co["cost_d" if d else "cost"])
            per[t] = row
        names = list(per[ts[0]])
        allt = {a: dict(original=mean([per[t][a]["original"] for t in ts]),
                        n=of(sum(int(per[t][a]["n"].split()[0]) for t in ts),
                             sum(int(per[t][a]["n"].split()[-1]) for t in ts)),
                        **{m: mean([per[t][a][m] for t in ts]) for m in ("gap", "tokens", "cost")}) for a in names}
        out[model] = dict(per_task=per, all_tasks=allt)
    return out


def print_best2(res):
    print("\n===== 3. the best of two plain replies at effort high (after the fact)")
    print("Per task, every unordered pair of the 4 plain replies at effort high (6 pairs): the share of pairs with "
          "at least one original reply, the mean of the pair's larger gap closed, and the pair's summed output "
          "tokens and cost. Beside it, one reply of each arm; for the drafts arms, tokens and cost include the three "
          "draft calls as the scorer adds them. Original and gap closed are against the 8 plain replies.")
    order = ["best of two high", "plain_high", "beat", "both", "beat_high"]
    label = lambda a: a if a == "best of two high" else NAMES[a] + " (one reply)"
    for model in ("opus", "sonnet"):
        if model not in res:
            continue
        r = res[model]
        print(model)
        rows = [[t, label(a), x["n"], x["original"], x["gap"], x["tokens"], x["cost"]]
                for t, row in r["per_task"].items() for a in order if a in row for x in [row[a]]]
        rows += [["mean over tasks", label(a), x["n"], x["original"], x["gap"], x["tokens"], x["cost"]]
                 for a in order if a in r["all_tasks"] for x in [r["all_tasks"][a]]]
        P.show(["task", "", "original (pairs or replies)", "share", "gap closed", "out tokens", "cost $"], rows)


# ------------------------------------------------------------------ 4. scored against the plain replies not seen

def heldout(D):
    out, cells = {}, {}
    for model in models(D):
        for arm in (a for a in DRAFT_ARMS if a in arms_of(D, model)):
            ts, per = D["tasks"][model], {}
            for t in ts:
                cell, pv = D["cells"][(model, t)], plain_by_sample(D, model, t)
                full = [pv[s] for s in sorted(pv)]
                high = {c["sample"]: D["vals"][c["id"]] for c in cell["plain_high"]}
                planned_plain = [scored(t, pv[s], [pv[u] for u in sorted(pv) if u != s]) for s in sorted(pv)]
                rs = dict(arm=[], arm_planned=[], high=[], high_planned=[], plain=[], plain_n=[0, 0])
                for c in cell[arm]:
                    ds = draft_samples(D, c)
                    held = [pv[s] for s in sorted(pv) if s not in ds]
                    v = D["vals"][c["id"]]
                    rs["arm"].append(scored(t, v, held))
                    rs["arm_planned"].append(scored(t, v, full))
                    rs["high"].append(scored(t, high[c["sample"]], held))
                    rs["high_planned"].append(scored(t, high[c["sample"]], full))
                    hp = held_plain(t, held)
                    rs["plain"].append({m: mean([float(x[m]) if m == "original" else x[m] for x in hp])
                                        for m in P.METRICS})
                    rs["plain_n"][0] += sum(x["original"] for x in hp)
                    rs["plain_n"][1] += len(hp)
                f = lambda xs, m: mean([float(x[m]) if m == "original" and x[m] is not None else x[m] for x in xs])
                per[t] = dict(
                    n=len(cell[arm]),
                    arm={m: f(rs["arm"], m) for m in P.METRICS}, arm_planned={m: f(rs["arm_planned"], m) for m in P.METRICS},
                    high={m: f(rs["high"], m) for m in P.METRICS},
                    high_planned={m: f(rs["high_planned"], m) for m in P.METRICS},
                    plain={m: mean([x[m] for x in rs["plain"]]) for m in P.METRICS},
                    plain_planned={m: f(planned_plain, m) for m in P.METRICS},
                    counts=dict(arm=[sum(x["original"] for x in rs["arm"]), len(rs["arm"])],
                                arm_planned=[sum(x["original"] for x in rs["arm_planned"]), len(rs["arm"])],
                                high=[sum(x["original"] for x in rs["high"]), len(rs["high"])],
                                high_planned=[sum(x["original"] for x in rs["high_planned"]), len(rs["high"])],
                                plain=rs["plain_n"],
                                plain_planned=[sum(x["original"] for x in planned_plain), len(planned_plain)]))
            allt = {}
            for side in ("arm", "arm_planned", "high", "high_planned", "plain", "plain_planned"):
                allt[side] = {m: mean([per[t][side][m] for t in ts]) for m in P.METRICS}
                allt[side]["count"] = [sum(per[t]["counts"][side][0] for t in ts),
                                       sum(per[t]["counts"][side][1] for t in ts)]
            cells[(model, arm)] = per
            out[f"{model} {arm}"] = dict(model=model, arm=arm, tasks=ts, per_task=per, all_tasks=allt)
    checks = {}
    if ("sonnet", "beat") in cells:
        per, ts = cells[("sonnet", "beat")], D["tasks"]["sonnet"]
        fam = {t: F.TASKS[t]["family"] for t in ts}
        checks["T2 held out (Sonnet, beat against plain, original)"] = dict(
            P.compare({t: per[t]["arm"]["original"] - per[t]["plain"]["original"] for t in ts}, fam),
            planned=P.compare({t: per[t]["arm_planned"]["original"] - per[t]["plain_planned"]["original"]
                               for t in ts}, fam))
    if ("sonnet", "beat_high") in cells:
        per, ts = cells[("sonnet", "beat_high")], D["tasks"]["sonnet"]
        fam = {t: F.TASKS[t]["family"] for t in ts}
        checks["T3 held out (Sonnet, beat_high against plain_high, original)"] = dict(
            P.compare({t: per[t]["arm"]["original"] - per[t]["high"]["original"] for t in ts}, fam),
            planned=P.compare({t: per[t]["arm_planned"]["original"] - per[t]["high_planned"]["original"]
                               for t in ts}, fam))
    out["checks"] = checks
    return out


def print_heldout(res):
    print("\n===== 4. scored against only the plain replies the arm did not see (after the fact)")
    print("Each drafts-arm reply (refused ones included, as not original) is scored against the 5 plain replies of "
          "its task and model that were not its drafts; the plain reply at effort high with the same sample number "
          "against the same 5; and those 5 plain replies each against the other 4, averaged per draft set. 'planned' "
          "is the scorer's figure: against all 8 (plain: each against the other 7). Shares are means over tasks of "
          "per-task means; counts are summed (the plain counts run over the 5 replies of every draft set, so a plain "
          "reply is counted once per set it is in).")
    rows = []
    for k, r in res.items():
        if k == "checks":
            continue
        a = r["all_tasks"]
        for side, name in (("arm", NAMES[r["arm"]]), ("high", "plain at effort high, same sample"),
                           ("plain", "plain, each against the other 4 (planned: 7)")):
            h, p = a[side], a[side + "_planned"]
            rows.append([r["model"], NAMES[r["arm"]] if side == "arm" else f"  {name} (sets of {r['arm']})",
                         of(*h["count"]), h["original"], of(*p["count"]), p["original"], h["gap"], p["gap"],
                         h["beats"], p["beats"]])
    P.show(["model", "arm", "original held out", "share", "original planned", "share", "gap held out",
            "gap planned", "beats held out", "beats planned"], rows)
    print("per task, original share held out (planned)")
    rows = []
    for k, r in res.items():
        if k == "checks":
            continue
        for t, x in r["per_task"].items():
            rows.append([r["model"], t, NAMES[r["arm"]]] + [f"{P.fmt(x[s]['original'])} ({P.fmt(x[s + '_planned']['original'])})"
                                                            for s in ("arm", "high", "plain")])
    P.show(["model", "task", "arm", "arm", "plain high, same sample", "plain"], rows)
    print("checks, not tests: the exact sign-flip test over tasks on the held-out shares")
    for name, x in res["checks"].items():
        p = x["planned"]
        print(f"  {name}: mean difference {P.fmt(x['mean'])}, p = {P.fmt(x['p'], 4)} over {x['n']} tasks "
              f"(planned figures: {P.fmt(p['mean'])}, p = {P.fmt(p['p'], 4)}); per task "
              + ", ".join(f"{t} {P.fmt(d)}" for t, d in x["per_task"].items()))
    print("Uneven pools: in the T2 check the arm is scored against 5 plain replies and plain against 4 (in the "
          "planned figures, 8 against 7); a smaller pool is easier to beat, so plain's share is favoured by the pool "
          "size. In the T3 check both sides are against the same 5. The 5 are not a random 5: they are the plain "
          "replies outside the arm's drafts, chosen by sample number.")


# ------------------------------------------------------------------ everything

def everything(D):
    return dict(reproduce=reproduce(D), repeat=repeat(D), kinds=kinds(D), best2=best2(D), heldout=heldout(D))


def _jsonable(x):
    if isinstance(x, dict):
        return {(" ".join(map(str, k)) if isinstance(k, tuple) else str(k)): _jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_jsonable(v) for v in x]
    return x


# ------------------------------------------------------------------ checks on synthetic values

def test():
    # repeats: addchain, smaller is better, best known 11, 13, 14
    d1, d2, d3 = ({"367": 12, "1019": 14, "2039": 16}, {"367": 11, "1019": 15, "2039": None},
                  {"367": 13, "1019": 15, "2039": 17})
    r = repeats("addchain", {"367": 11, "1019": 14, "2039": 15}, [d1, d2, d3])
    assert (r["right"], r["repeated"], r["at_best"], r["below"], r["every"], r["one"]) == (3, 2, 1, 1, 0, 0)
    r = repeats("addchain", dict(d1), [d1, d2, d3])
    assert (r["repeated"], r["every"], r["one"], r["at_best"]) == (3, 1, 1, 0)
    r = repeats("addchain", {"367": 11, "1019": 15, "2039": 17}, [d1, d2, d3])     # each from a different draft
    assert (r["every"], r["one"]) == (1, 0)
    r = repeats("addchain", {"367": None, "1019": 14, "2039": 16}, [d1])            # a wrong case
    assert (r["right"], r["repeated"], r["every"], r["one"]) == (2, 2, 0, 0)
    assert repeats("addchain", {"367": None, "1019": None, "2039": None}, [d1])["right"] == 0
    assert add(add({}, dict(a=1, b=2)), dict(a=3, b=0)) == dict(a=4, b=2)
    # floats: equal to 1e-9; the best known reached to 1e-6
    best7 = F.TASKS["spread"]["best"]["n=7"]
    assert same(0.5, 0.5 + 1e-12) and not same(0.5, 0.5 + 1e-7) and not same(None, None)
    assert standing("spread", "n=7", 0.535898) == "best" and standing("spread", "n=7", 0.5358) == "short"
    assert standing("spread", "n=7", best7 + 1e-3) == "above" and standing("addchain", "367", 12) == "short"
    assert standing("addchain", "367", 11) == "best" and standing("addchain", "367", 10) == "above"
    # the kind of an original reply, by the cases that make it original
    pool = [{"367": 13, "1019": 15, "2039": 16}, {"367": 12, "1019": None, "2039": 16}]
    assert original_cases("addchain", {"367": 11, "1019": 14, "2039": 16}, pool) == ["367", "1019"]
    assert kind("addchain", {"367": 11, "1019": 14, "2039": 16}, pool) == "best"
    assert kind("addchain", {"367": 12, "1019": 14, "2039": 17}, pool) == "short"
    assert kind("addchain", {"367": 12, "1019": 15, "2039": 16}, pool) is None
    assert kind("addchain", {"367": 10, "1019": 15, "2039": 16}, pool) == "above"
    assert vtuple("spread", {"n=7": 0.1 + 0.2, "n=10": None, "n=13": 1}) == (0.3, None, 1)
    # the normal forms take out only what the checker ignores
    rec = lambda task, lines: dict(reply=dict(result="\n".join("CLAIM: " + x for x in lines), is_error=False))
    a = constructions(rec("snake", ["d=5: 00000, 00001, 00011", "d=6: 000000, 000001", "d=7: 0000000, 0000011"]), "snake")
    b = constructions(rec("snake", ["d=5: 00011, 00001, 00000", "d=6: 000000, 000001", "d=7: 0000000, 0000001"]), "snake")
    assert a["d=5"] == b["d=5"] and a["d=6"] == b["d=6"] and a["d=7"] is None and b["d=7"] is not None
    q1 = constructions(rec("queens", ["n=8: W (1,1) (1,2); B (4,3) (4,6)"]), "queens")
    q2 = constructions(rec("queens", ["n=8: White: (4,6) (4,3); Black: (1,2) (1,1)"]), "queens")
    assert q1["n=8"] == q2["n=8"] is not None and q1["n=10"] is None
    c1 = constructions(rec("divchain", ["N=30: 3, 6, 2, 8", "N=30: 1, 2"]), "divchain")
    c2 = constructions(rec("divchain", ["N=30: 8, 2, 6, 3"]), "divchain")
    assert c1["N=30"] == c2["N=30"] == (3, 6, 2, 8)                              # the first claim for a case counts
    w = constructions(rec("worst", ["Heapsort: 9, 8, 7, 6, 5, 4, 3, 2, 1", "merge sort: 1, 2"]), "worst")
    assert w["heap sort"] == (9, 8, 7, 6, 5, 4, 3, 2, 1) and w["merge sort"] is None
    p = constructions(rec("spread", ["n=7: (0,0) (0.5,0) (1,0) (0,0.5) (0.5,0.5) (1,0.5) (0,1)"]), "spread")
    assert p["n=7"][0] == (0.0, 0.0) and len(p["n=7"]) == 7
    ch = constructions(rec("addchain", ["367: 1, 2, 3", "1019: 1, 2"]), "addchain")
    assert ch == {"367": None, "1019": None, "2039": None}                       # wrong chains are no answer
    assert constructions(dict(reply=dict(result=None, is_error=True)), "addchain")["367"] is None
    # pairs: a refused reply closes no gap and is not original
    s = lambda o, g, tok: (dict(original=o, gap=g, beats=0.5), tok, tok / 1000)
    ps = pairs("addchain", [s(True, 1.0, 100), s(False, 0.0, 200), s(False, 0.5, 300), s(False, 0.0, 400)])
    assert len(ps) == 6 and sum(x["original"] for x in ps) == 3
    assert [x["gap"] for x in ps] == [1.0, 1.0, 1.0, 0.5, 0.0, 0.5] and ps[0]["tokens"] == 300
    # held out: each of the plain replies against the others
    held = [{"367": 12, "1019": 15, "2039": 16}, {"367": 13, "1019": 15, "2039": 16}, {"367": 13, "1019": 15, "2039": 17}]
    hp = held_plain("addchain", held)
    assert [x["original"] for x in hp] == [True, False, False]
    assert scored("addchain", {"367": None, "1019": None, "2039": None}, held)["original"] is False
    assert scored("addchain", {"367": None, "1019": None, "2039": None}, held)["gap"] == 0.0
    print("study3extra: all checks passed")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["repeat", "kinds", "best2", "heldout", "all", "test"])
    ap.add_argument("--json")
    a = ap.parse_args()
    if a.cmd == "test":
        test()
        sys.exit()
    D = load_data()
    if a.cmd == "repeat":
        out = repeat(D)
        print_repeat(out)
    elif a.cmd == "kinds":
        out = kinds(D)
        print_kinds(out)
    elif a.cmd == "best2":
        out = best2(D)
        print_best2(out)
    elif a.cmd == "heldout":
        out = heldout(D)
        print_heldout(out)
    else:
        out = everything(D)
        print_reproduce(out["reproduce"])
        print_repeat(out["repeat"])
        print_kinds(out["kinds"])
        print_best2(out["best2"])
        print_heldout(out["heldout"])
    if a.json:
        with open(a.json, "w") as fh:
            json.dump(_jsonable(out), fh, indent=1, default=str)
        print(f"written {a.json}")
