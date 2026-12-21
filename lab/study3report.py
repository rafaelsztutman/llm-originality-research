"""Reports on the third study's batch (study3-plan.md): cost and failed calls during the run, figures and tests
after the batch of a model is complete.

  python3 -B lab/study3report.py status [--model sonnet]     # cost and failed calls; judges no answer
  python3 -B lab/study3report.py score [--json PATH]         # only for a model whose batch is complete
  python3 -B lab/study3report.py test                        # synthetic records, no model call, no results read
"""
import argparse
import json
import os
import random
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import families as F  # noqa: E402
import study3 as S  # noqa: E402

NAMES = {"plain": "plain", "plain_high": "plain at effort high", "plain_xhigh": "plain at effort xhigh",
         "keep": "keep going (level 2)", "beat": "beat the drafts (level 3)", "both": "both (level 4)"}
METRICS = ("original", "gap", "beats")
METRIC_NAMES = {"original": "original", "gap": "gap closed", "beats": "beats a plain reply"}
SEED, RESAMPLES = 20261215, 10000


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def fmt(v, d=3):
    return "-" if v is None else f"{v:.{d}f}" if isinstance(v, float) else str(v)


def show(headers, rows, indent="  "):
    rows = [[fmt(x) if not isinstance(x, str) else x for x in row] for row in rows]
    w = [max(len(str(x)) for x in col) for col in zip(headers, *rows)]
    for row in [headers] + rows:
        print(indent + "  ".join(str(x).ljust(n) for x, n in zip(row, w)).rstrip())


# ------------------------------------------------------------------ which calls are done

def missing(calls, done, att):
    """The ids of the calls not done: neither usable nor refused, and attempted fewer than two times."""
    ok = lambda r: r is not None and (S.usable(r) or S.refused(r))
    return [c["id"] for c in calls if not ok(done.get(c["id"])) and att.get(c["id"], 0) < 2]


def status(done, att, tasks, models=S.MODELS, every=None):
    """Per model and arm: calls planned, usable, refused, failed, still to run, cost, output tokens, wall seconds.
    `every` is every attempt made (for the cost); by default the records kept in `done`. No answer is judged."""
    every = list(done.values()) if every is None else every
    calls = S.spec_batch(tasks) + S.spec_batch(tasks, optional=True)
    planned = {c["id"] for c in calls}
    rows, total, flagged, out = [], {}, [], {}
    for model in models:
        for arm in S.ARMS:
            cs = [c for c in calls if c["model"] == model and c["arm"] == arm]
            if not cs:
                continue
            rs = [done[c["id"]] for c in cs if c["id"] in done]
            ok = [r for r in rs if S.usable(r)]
            ref = [r for r in rs if S.refused(r)]
            failed = [r for r in rs if not S.usable(r) and not S.refused(r)]
            ids = {c["id"] for c in cs}
            spent = S.cost([r for r in every if r["id"] in ids])
            toks = sorted(S.out_tokens(r) for r in rs)
            secs = sorted((r.get("reply") or {}).get("wall_seconds") or 0 for r in rs)
            fig = dict(planned=len(cs), usable=len(ok), refused=len(ref), failed=len(failed),
                       to_run=len(missing(cs, done, att)), cost=spent,
                       cost_per_usable=_mean([S.cost([r]) for r in ok]),
                       tokens_median=S._median(toks), tokens_max=max(toks or [None], key=lambda x: x or 0),
                       wall_median=S._median(secs), wall_max=max(secs or [None], key=lambda x: x or 0))
            out[f"{model} {arm}"] = fig
            rows.append([model, NAMES[arm] + (" (optional)" if arm == "plain_xhigh" else "")] + list(fig.values()))
            for k in ("planned", "usable", "refused", "failed", "to_run", "cost"):
                for key in (model, "all"):
                    total.setdefault(key, {}).setdefault(k, 0)
                    total[key][k] += fig[k]
            flagged += [(r["id"], "refused") for r in ref]
            flagged += [(r["id"], "failed twice") for r in failed if att.get(r["id"], 0) >= 2]
    stray = sorted({r["id"] for r in every} - planned)
    return dict(rows=rows, per_arm=out, totals=total, flagged=flagged, not_planned=stray)


def print_status(st):
    print("batch: cost and failed calls (no answer is judged)")
    show(["model", "arm", "planned", "usable", "refused", "failed", "to run", "cost $", "$/usable",
          "tokens med", "tokens max", "secs med", "secs max"], st["rows"])
    print("totals")
    show(["", "planned", "usable", "refused", "failed", "to run", "cost $"],
         [[k] + list(v.values()) for k, v in sorted(st["totals"].items(), key=lambda kv: kv[0] == "all")])
    print("refused or failed twice: " + (", ".join(f"{i} ({why})" for i, why in st["flagged"]) or "none"))
    if st["not_planned"]:
        print(f"records not in the plan: {len(st['not_planned'])}: {', '.join(st['not_planned'][:10])}")


# ------------------------------------------------------------------ figures per task, model and arm

def judged(r, task):
    """Per case the value, or None; a missing, unusable or refused reply is None in every case."""
    if r is None or not S.usable(r):
        return {c: None for c in F.TASKS[task]["cases"]}
    return F.judge_reply(task, r["reply"]["result"])[0]


def sampling_k(arm_tokens, plain_tokens):
    """The arm's mean output tokens over plain's, rounded, at least 1 and at most 7."""
    if not plain_tokens or arm_tokens is None:
        return 1
    return max(1, min(7, int(arm_tokens / plain_tokens + 0.5)))


def costs(cs, done):
    """Mean output tokens and cost per reply made, alone and with the draft calls (prior_ids) added."""
    rs = [done[c["id"]] for c in cs if c["id"] in done]
    drafts = [[done[p] for p in (r.get("prior_ids") or []) if p in done] for r in rs]
    return dict(tokens=_mean([S.out_tokens(r) for r in rs]), cost=_mean([S.cost([r]) for r in rs]),
                tokens_d=_mean([S.out_tokens(r) + sum(map(S.out_tokens, d)) for r, d in zip(rs, drafts)]),
                cost_d=_mean([S.cost([r] + d) for r, d in zip(rs, drafts)]))


def task_figures(task, by_arm, vals, done):
    """by_arm: arm -> its planned calls in sample order. Plain reply i is compared with the other 7."""
    plain = [vals[c["id"]] for c in by_arm["plain"]]
    others = [plain[:i] + plain[i + 1:] for i in range(len(plain))]
    n_cases = len(F.TASKS[task]["cases"])
    pc = costs(by_arm["plain"], done)
    figs = {}
    for arm, cs in by_arm.items():
        vs = [vals[c["id"]] for c in cs]
        comp = others if arm == "plain" else [plain] * len(vs)
        gaps = [S.gap_closed(task, v, o) for v, o in zip(vs, comp)]
        fig = dict(n=len(vs), original=sum(S.original(task, v, o) for v, o in zip(vs, comp)) / len(vs),
                   gap=_mean(gaps), gap_no_room=sum(g is None for g in gaps),
                   beats=_mean([S.superiority(task, v, o) for v, o in zip(vs, comp)]),
                   wrong=sum(x is None for v in vs for x in v.values()) / (len(vs) * n_cases), **costs(cs, done))
        if arm != "plain":
            k = fig["k"] = sampling_k(fig["tokens_d"], pc["tokens"])
            fig["sampling"] = _mean([S.superiority(task, v, plain, k=k) for v in vs])
            fig["plain_best_of_k"] = _mean([S.superiority(task, v, o, k=min(k, len(o)))
                                            for v, o in zip(plain, others)])
        figs[arm] = fig
    return figs


# ------------------------------------------------------------------ tests over tasks

def interval(diffs, resamples=RESAMPLES, seed=SEED):
    """95% percentile interval of the mean, tasks resampled with replacement."""
    if not diffs:
        return None, None
    rng = random.Random(seed)
    means = sorted(sum(rng.choices(diffs, k=len(diffs))) / len(diffs) for _ in range(resamples))
    return means[int(0.025 * resamples)], means[int(0.975 * resamples) - 1]


def compare(per_task, families):
    """per_task: task -> difference (None is left out). Mean, sign-flip p, smallest p possible, interval, and the
    mean per family."""
    ts = [t for t, d in per_task.items() if d is not None]
    diffs = [per_task[t] for t in ts]
    lo, hi = interval(diffs)
    fam = {}
    for t in ts:
        fam.setdefault(families[t], []).append(per_task[t])
    return dict(n=len(diffs), left_out=len(per_task) - len(diffs), mean=_mean(diffs),
                p=S.signflip(diffs) if diffs else None, p_min=2 / 2 ** len(diffs) if diffs else None,
                lo=lo, hi=hi, per_task=per_task, per_family={f: _mean(v) for f, v in sorted(fam.items())})


def same_sign(xs):
    return all(x > 0 for x in xs) or all(x < 0 for x in xs)


def score(done, att, tasks, models=S.MODELS, vals=None):
    """Every figure and test for each model whose batch is complete. `vals` (id -> values) skips judging."""
    res = {}
    for model in models:
        calls = [c for c in S.spec_batch(tasks) if c["model"] == model]
        opt = [c for c in S.spec_batch(tasks, optional=True) if c["model"] == model]
        miss = missing(calls, done, att)
        if miss or not calls:
            res[model] = dict(complete=False, missing=miss, planned=len(calls))
            continue
        opt_miss = missing(opt, done, att)
        use = calls + (opt if opt and not opt_miss else [])
        v = vals if vals is not None else {c["id"]: judged(done.get(c["id"]), c["task"]) for c in use}
        ts = list(dict.fromkeys(c["task"] for c in use))
        fam = {t: F.TASKS[t]["family"] for t in ts}
        figs = {}
        for t in ts:
            by_arm = {}
            for c in sorted((c for c in use if c["task"] == t), key=lambda c: c["sample"]):
                by_arm.setdefault(c["arm"], []).append(c)
            figs[t] = task_figures(t, by_arm, v, done)
        arms = [a for a in S.ARMS if a in figs[ts[0]]]
        arm_tokens = {a: _mean([figs[t][a]["tokens_d"] for t in ts]) for a in arms}
        tests = []
        for arm in arms[1:]:
            for m in METRICS:
                r = compare({t: _sub(figs[t][arm][m], figs[t]["plain"][m]) for t in ts}, fam)
                conf = model == "sonnet" and arm == "beat" and m == "original"
                tests.append(dict(r, arm=arm, base="plain", metric=m, label="confirmatory (T2)" if conf else
                                  "uncorrected, descriptive"))
        thinking = [dict(compare({t: _sub(figs[t][arm][m], figs[t][base][m]) for t in ts}, fam), arm=arm,
                         base=base, metric=m, tokens=arm_tokens[arm], base_tokens=arm_tokens[base])
                    for arm in ("keep", "beat", "both") if arm in arms
                    for base in ("plain_high", "plain_xhigh") if base in arms for m in ("original", "gap")]
        sampling = [dict(compare({t: _sub(figs[t][arm]["sampling"], figs[t][arm]["plain_best_of_k"]) for t in ts},
                                 fam), arm=arm) for arm in arms[1:]]
        res[model] = dict(complete=True, tasks=ts, families=fam, arms=arms, figures=figs, tests=tests,
                          thinking=thinking, sampling=sampling, arm_tokens=arm_tokens,
                          optional=("included" if opt and not opt_miss else
                                    f"not complete ({len(opt_miss)} of {len(opt)} calls missing), not reported"
                                    if opt else "none planned"))
    return res


def _sub(a, b):
    return None if a is None or b is None else a - b


# ------------------------------------------------------------------ printing

def _test_row(r, first):
    return [first, r["n"], r["left_out"], r["mean"], r["p"], r["p_min"], f"[{fmt(r['lo'])}, {fmt(r['hi'])}]",
            "; ".join(f"{f.split()[0]} {fmt(x)}" for f, x in r["per_family"].items())]


def print_score(res):
    for model, r in res.items():
        print(f"\n===== {model}")
        if not r["complete"]:
            print(f"the batch is not complete: {len(r['missing'])} of {r['planned']} planned calls are neither "
                  f"usable nor refused nor attempted twice; nothing is scored for {model}")
            if r["missing"]:
                print("  missing: " + ", ".join(r["missing"][:12]) + (" ..." if len(r["missing"]) > 12 else ""))
            continue
        ts, fam, figs = r["tasks"], r["families"], r["figures"]
        print(f"{len(ts)} tasks from {len(set(fam.values()))} families; "
              f"optional part (effort xhigh): {r['optional']}")
        if model == "opus":
            print(f"Opus: every figure is descriptive only; no claim across families is made "
                  f"({len(ts)} tasks, {len(set(fam.values()))} families).")
        rows = []
        for t in ts:
            for a in r["arms"]:
                f = figs[t][a]
                rows.append([t, fam[t].split()[0], NAMES[a], f["n"], f["original"], f["gap"], f["beats"],
                             f["wrong"], f["tokens"], f["cost"], f["tokens_d"] if a in ("beat", "both") else None,
                             f["cost_d"] if a in ("beat", "both") else None])
        for name, group in [(f"family {f}", [t for t in ts if fam[t] == f]) for f in sorted(set(fam.values()))] + [
                ("all tasks", ts)]:
            for a in r["arms"]:
                rows.append([name, "", NAMES[a], ""] + [_mean([figs[t][a][k] for t in group]) for k in
                            ("original", "gap", "beats", "wrong", "tokens", "cost")] + [
                    _mean([figs[t][a][k] for t in group]) if a in ("beat", "both") else None
                    for k in ("tokens_d", "cost_d")])
        print("figures per task, family and arm (family rows: mean over the family's tasks; '+drafts' adds the "
              "three draft calls)")
        show(["task", "fam", "arm", "n", "original", "gap closed", "beats plain", "wrong", "out tokens", "cost $",
              "tokens+drafts", "cost+drafts"], rows)
        no_room = sum(figs[t]["plain"]["gap"] is None for t in ts)
        print(f"tasks where no plain reply has a case with room for gap closed: {no_room} "
              "(each test's 'left out' counts the tasks with no figure on either side)")
        print("\narm minus plain's own figure, per task; sign-flip p over tasks; interval from resampling tasks")
        show(["test", "tasks", "left out", "mean diff", "p", "min p", "95% interval", "per family"],
             [_test_row(x, f"{NAMES[x['arm']]}: {METRIC_NAMES[x['metric']]} ({x['label']})") for x in r["tests"]])
        for x in r["tests"]:
            if x["label"].startswith("confirmatory"):
                ok = x["p"] is not None and x["p"] < 0.05 and x["mean"] > 0
                print(f"confirmatory test T2 (beat the drafts against plain on Sonnet, original): mean difference "
                      f"{fmt(x['mean'])} over {x['n']} tasks, p = {fmt(x['p'], 4)}: "
                      + ("confirmed" if ok else "not confirmed"))
                fams = list(x["per_family"].values())
                print("  per-family mean differences " + (
                    "all have the same sign" if same_sign(fams) else
                    "do not all have the same sign: not holding across families"))
        print("\ncontrol for more thinking (uncorrected, descriptive); tokens include the drafts")
        show(["arm", "against", "measure", "tasks", "mean diff", "p", "95% interval", "arm tokens", "base tokens"],
             [[NAMES[x["arm"]], NAMES[x["base"]], METRIC_NAMES[x["metric"]], x["n"], x["mean"], x["p"],
               f"[{fmt(x['lo'])}, {fmt(x['hi'])}]", x["tokens"], x["base_tokens"]] for x in r["thinking"]])
        print("\ncontrol for more sampling: the arm's reply against the best of k plain replies, beside a plain "
              "reply against the best of k of the other 7")
        show(["task", "arm", "k", "arm", "plain", "diff"],
             [[t, NAMES[x["arm"]], figs[t][x["arm"]]["k"], figs[t][x["arm"]]["sampling"],
               figs[t][x["arm"]]["plain_best_of_k"], x["per_task"][t]] for x in r["sampling"] for t in ts])
        show(["arm (uncorrected, descriptive)", "tasks", "left out", "mean diff", "p", "min p", "95% interval",
              "per family"],
             [_test_row(x, NAMES[x["arm"]]) for x in r["sampling"]])


# ------------------------------------------------------------------ checks on synthetic records

def _rec(cid, arm, tokens, text="", prior=(), error=False):
    return dict(id=cid, arm=arm, prior_ids=list(prior), reply=dict(
        result=text, is_error=error, total_cost_usd=tokens / 1000, wall_seconds=10,
        modelUsage={"m": {"outputTokens": tokens}}))


def test():
    tasks = {"sonnet": ["sidon"], "opus": []}
    calls = S.spec_batch(tasks)
    ids = {(c["arm"], c["sample"]): c["id"] for c in calls}
    plain_ids = [ids[("plain", s)] for s in range(8)]
    done = {i: _rec(i, "plain", 1000) for i in plain_ids}
    done.update({ids[("plain_high", s)]: _rec(ids[("plain_high", s)], "plain_high", 20000) for s in range(4)})
    for s in (0, 2, 3):
        done[ids[("beat", s)]] = _rec(ids[("beat", s)], "beat", 1000, prior=plain_ids[s:s + 3])
    done[ids[("beat", 2)]]["reply"].update(is_error=True, result="API Error: request refused (usage policy)")
    for s in range(4):
        done[ids[("both", s)]] = _rec(ids[("both", s)], "both", 500, prior=plain_ids[4:7])
    att = {i: 1 for i in done}
    # completeness: the beat call with sample 1 was never made
    assert missing(calls, done, att) == [ids[("beat", 1)]]
    assert score(done, att, tasks)["sonnet"]["complete"] is False
    done[ids[("beat", 1)]] = _rec(ids[("beat", 1)], "beat", 0, prior=plain_ids[1:4], error=True)
    att[ids[("beat", 1)]] = 1
    assert missing(calls, done, att) == [ids[("beat", 1)]]           # failed once: due one more run
    att[ids[("beat", 1)]] = 2
    assert missing(calls, done, att) == [] and S.refused(done[ids[("beat", 2)]])
    # judging: a missing, failed or refused reply is wrong in every case
    text = "\n".join("CLAIM: " + a for a in F.plain_answers("sidon").values())
    good = judged(dict(reply=dict(result=text, is_error=False)), "sidon")
    assert all(isinstance(x, int) for x in good.values())
    assert judged(None, "sidon") == judged(done[ids[("beat", 2)]], "sidon") == {c: None for c in good}
    # a hand-computed example, values given directly
    base = {"N=50": 8, "N=100": 11, "N=200": 14}
    vals = {c["id"]: dict(base) for c in calls}
    vals[plain_ids[0]]["N=50"] = 9
    vals[ids[("beat", 0)]] = {"N=50": 9, "N=100": 12, "N=200": 15}
    vals[ids[("beat", 1)]] = vals[ids[("beat", 2)]] = {c: None for c in base}
    res = score(done, att, tasks, vals=vals)["sonnet"]
    f = res["figures"]["sidon"]
    assert abs(f["plain"]["original"] - 1 / 8) < 1e-12 and f["beat"]["original"] == 0.25   # plain against 7
    assert abs(f["plain"]["gap"] - (1 / 3) / 8) < 1e-12 and abs(f["beat"]["gap"] - (2 / 3) / 4) < 1e-12
    assert abs(f["beat"]["beats"] - (47 / 48 + 0 + 0 + 23 / 48) / 4) < 1e-12
    assert f["beat"]["wrong"] == 0.5 and f["beat"]["n"] == 4 and f["plain"]["wrong"] == 0
    # costs: the drafts' tokens are added for beat and both; the failed beat call counts with its own tokens
    assert f["beat"]["tokens"] == 750 and f["beat"]["tokens_d"] == 3750
    assert f["both"]["tokens_d"] == 3500 and abs(f["both"]["cost_d"] - 3.5) < 1e-12
    # the k of the sampling control: 3750/1000 -> 4, 3500/1000 -> 4, 20000/1000 -> 7 at most
    assert (f["beat"]["k"], f["both"]["k"], f["plain_high"]["k"]) == (4, 4, 7)
    assert sampling_k(400, 1000) == 1 and sampling_k(None, 1000) == 1
    pv = [vals[i] for i in plain_ids]
    want = sum(S.superiority("sidon", pv[i], pv[:i] + pv[i + 1:], k=4) for i in range(8)) / 8
    assert abs(f["beat"]["plain_best_of_k"] - want) < 1e-12
    assert abs(f["plain_high"]["plain_best_of_k"] - sum(
        S.superiority("sidon", pv[i], pv[:i] + pv[i + 1:], k=7) for i in range(8)) / 8) < 1e-12
    t2 = [x for x in res["tests"] if x["label"].startswith("confirmatory")]
    assert len(t2) == 1 and t2[0]["arm"] == "beat" and t2[0]["metric"] == "original"
    assert abs(t2[0]["mean"] - (0.25 - 1 / 8)) < 1e-12 and t2[0]["p_min"] == 1.0
    assert res["optional"].startswith("not complete")
    # the interval: deterministic, and it holds the mean
    d = [0.1, 0.3, -0.2, 0.5, 0.25, 0.0, 0.4]
    lo, hi = interval(d)
    assert (lo, hi) == interval(d) and lo <= sum(d) / len(d) <= hi and interval([0.2] * 5) == (0.2, 0.2)
    c = compare({"a": 0.5, "b": 0.25, "c": None}, {"a": "X", "b": "Y", "c": "Y"})
    assert c["n"] == 2 and c["left_out"] == 1 and c["p_min"] == 0.5 and same_sign(c["per_family"].values())
    # status judges no answer
    real, F.judge_reply = F.judge_reply, None
    try:
        st = status(done, att, tasks, models=("sonnet",))
    finally:
        F.judge_reply = real
    b = st["per_arm"]["sonnet beat"]
    assert (b["planned"], b["usable"], b["refused"], b["failed"], b["to_run"]) == (4, 2, 1, 1, 0)
    assert st["per_arm"]["sonnet plain_xhigh"]["to_run"] == 2 and len(st["flagged"]) == 2
    print("study3report: all checks passed")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["status", "score", "test"])
    ap.add_argument("--model", choices=S.MODELS)
    ap.add_argument("--json")
    ap.add_argument("--drop", action="append", default=[],
                    help="with --model: leave this task out for that model (a recorded departure from the plan)")
    a = ap.parse_args()
    models = (a.model,) if a.model else S.MODELS
    if a.cmd == "test":
        test()
        sys.exit()
    done, att, tasks = S.load("batch"), S.attempts("batch"), S.tasks_by_model()
    if a.drop:
        if not a.model:
            sys.exit("--drop needs --model")
        tasks = dict(tasks, **{a.model: [t for t in tasks[a.model] if t not in a.drop]})
        print(f"left out for {a.model}, a departure from the plan: {', '.join(a.drop)}")
    if a.cmd == "status":
        out = status(done, att, tasks, models, S.records("batch"))
        print_status(out)
    else:
        out = score(done, att, tasks, models)
        print_score(out)
    if a.json:
        with open(a.json, "w") as fh:
            json.dump(out, fh, indent=1, default=str)
        print(f"written {a.json}")
