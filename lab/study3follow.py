"""The third study's follow-up runs (study3-plan.md, "Follow-up runs after review round 5", 16 December 2026).

  A. Sonnet, its 7 tasks: beat the drafts at effort high (`beat_high`), 4 calls a task. Call s is shown the same
     three drafts as the batch's `beat` call s, so only the effort differs.
  B. Opus, its 3 reported tasks: a plain request at effort xhigh (`plain_xhigh`), 4 calls a task.

The records go to results/study3-follow.jsonl. The batch's file is read and never written.

  python3 -B lab/study3follow.py dry
  python3 -B lab/study3follow.py run --model sonnet --max-cost 30 --workers 3 [--limit 3]
  python3 -B lab/study3follow.py run --model opus --max-cost 80 --workers 1 [--limit 1]
  python3 -B lab/study3follow.py status
  python3 -B lab/study3follow.py score [--json PATH]     # only for a model whose follow-up calls are complete
  python3 -B lab/study3follow.py test
"""
import argparse
import json
import os
import sys
import threading
from concurrent.futures import ThreadPoolExecutor

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import families as F  # noqa: E402
import run as R  # noqa: E402
import study3 as S  # noqa: E402
import study3report as P  # noqa: E402

S.PATH["follow"] = os.path.join(R.RESULTS, "study3-follow.jsonl")
N = 4
OPUS_TASKS = ("spread", "heilbronn", "divchain")     # the three reported; `snake` was dropped on cost in part (c)
# arm -> (model, effort, the batch arm whose prompt it uses, seconds before a call is given up)
ARMS = {"beat_high": ("sonnet", "high", "beat", 3600), "plain_xhigh": ("opus", "xhigh", "plain", 7200)}
BASE = {"beat_high": "plain_high", "plain_xhigh": "plain_high"}
NAMES = dict(P.NAMES, beat_high="beat the drafts at effort high")


def spec():
    by = S.tasks_by_model()
    tasks = {"sonnet": by["sonnet"], "opus": [t for t in by["opus"] if t in OPUS_TASKS]}
    return [dict(id=f"s3f-{task}-{model}-{arm}-{s}", part="follow", task=task, model=model, arm=arm, effort=effort,
                 sample=s) for arm, (model, effort, _, _) in ARMS.items() for task in tasks[model] for s in range(N)]


def prompt_for(c, plain):
    return S.prompt_for(dict(c, arm=ARMS[c["arm"]][2]), plain)


def run(models, max_cost, workers, limit):
    if os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY is set. This project only uses the subscription. Unset it and rerun.")
    before = S.records("follow")
    state = dict(spent=S.cost(before), started=0, fails=0, stop=None,
                 dearest={m: max([S.cost([r]) for r in before if r["model"] == m] or [0.0]) for m in S.MODELS})
    floor = {"sonnet": 1.0, "opus": 4.0}     # no call is started unless this much is left under the cap
    flying, lock = [], threading.Lock()
    plain = S.plain_index("batch")
    print(f"follow-up: spent so far ${state['spent']:.2f}, cap ${max_cost}")

    def one(c):
        prompt, prior = prompt_for(c, plain)
        if prompt is None:
            return "fewer than three drafts"
        with lock:
            if state["stop"]:
                return state["stop"]
            if limit and state["started"] >= limit:
                return "the size of this part"
            price = lambda m: max(state["dearest"][m], floor[m])
            if state["spent"] + sum(price(m) for m in flying + [c["model"]]) > max_cost:
                return "the cost cap"
            flying.append(c["model"])
            state["started"] += 1
        try:
            reply = R.call_claude(c["model"], prompt, c["effort"], ARMS[c["arm"]][3])
        finally:
            with lock:
                flying.remove(c["model"])
        rec = dict(c, prompt=prompt, prior_ids=prior, reply=reply, system=S.SYSTEM)
        paid = reply.get("total_cost_usd") or 0
        with lock:
            if S.limit_hit(rec):
                rec["limit_hit"] = True
                state["stop"] = "the subscription's limit"
            state["fails"] = 0 if S.usable(rec) else state["fails"] + 1
            if state["fails"] >= 3 and not state["stop"]:
                state["stop"] = "three failed calls in a row"
            state["spent"] += paid
            state["dearest"][c["model"]] = max(state["dearest"][c["model"]], paid)
            with open(S.PATH["follow"], "a") as f:
                f.write(json.dumps(rec) + "\n")
            kind = "reply" if S.usable(rec) else "limit" if rec.get("limit_hit") else "refused" if S.refused(rec) else "failed"
            print(f"{c['id']}: ${paid:.3f}, {reply.get('wall_seconds')}s, {S.out_tokens(rec)} tokens, {kind}", flush=True)
        return rec

    todo = S.open_calls([c for c in spec() if c["model"] in models], S.load("follow"), S.attempts("follow"))
    todo.sort(key=lambda c: c["sample"])     # one call of every task before the second of any
    with ThreadPoolExecutor(max(1, workers)) as ex:
        outs = list(ex.map(one, todo))
    ran = [o for o in outs if isinstance(o, dict)]
    why = sorted({o for o in outs if isinstance(o, str)})
    print(f"{len(ran)} of {len(todo)} calls run, {sum(S.usable(r) for r in ran)} with a reply, "
          f"{sum(S.refused(r) for r in ran)} refused, spent ${state['spent']:.2f}"
          + (f"; not started: {len(outs) - len(ran)} ({'; '.join(why)})" if why else ""))


def status():
    done, att, every = S.load("follow"), S.attempts("follow"), S.records("follow")
    rows = []
    for arm, (model, _, _, _) in ARMS.items():
        cs = [c for c in spec() if c["arm"] == arm]
        rs = [done[c["id"]] for c in cs if c["id"] in done]
        ids = {c["id"] for c in cs}
        rows.append([model, NAMES[arm], len(cs), sum(map(S.usable, rs)), sum(map(S.refused, rs)),
                     len(P.missing(cs, done, att)), S.cost([r for r in every if r["id"] in ids]),
                     P._mean([S.out_tokens(r) for r in rs]), max([S.cost([r]) for r in rs] or [0.0])])
    P.show(["model", "arm", "planned", "usable", "refused", "to run", "cost $", "tokens mean", "dearest $"], rows)
    print(f"total ${S.cost(every):.2f} over {len(every)} calls made")


def exact_interval(diffs, step=0.001):
    """The shifts d for which the exact sign-flip test of (diffs - d) has p >= 0.05: its smallest and largest."""
    lo, hi = min(diffs), max(diffs)
    grid = [lo + i * step for i in range(int((hi - lo) / step) + 2)]
    keep = [d for d in grid if S.signflip([x - d for x in diffs]) >= 0.05]
    return (min(keep), max(keep)) if keep else (None, None)


def score(done=None, att=None, vals=None):
    batch = S.load("batch")
    done = S.load("follow") if done is None else done
    att = S.attempts("follow") if att is None else att
    both = dict(batch, **done)
    res = {}
    for arm, (model, _, _, _) in ARMS.items():
        mine = [c for c in spec() if c["arm"] == arm]
        miss = P.missing(mine, done, att)
        if miss:
            res[arm] = dict(complete=False, missing=miss, planned=len(mine))
            continue
        ts = list(dict.fromkeys(c["task"] for c in mine))
        old = [c for c in S.spec_batch() if c["model"] == model and c["task"] in ts]
        use = old + mine
        v = vals if vals is not None else {c["id"]: P.judged(both.get(c["id"]), c["task"]) for c in use}
        fam = {t: F.TASKS[t]["family"] for t in ts}
        figs = {}
        for t in ts:
            by_arm = {}
            for c in sorted((c for c in use if c["task"] == t), key=lambda c: c["sample"]):
                by_arm.setdefault(c["arm"], []).append(c)
            figs[t] = P.task_figures(t, by_arm, v, both)
        arms = list(figs[ts[0]])
        counts = {a: (sum(round(figs[t][a]["original"] * figs[t][a]["n"]) for t in ts),
                      sum(figs[t][a]["n"] for t in ts)) for a in arms}
        refused = sum(S.refused(done[c["id"]]) for c in mine if c["id"] in done)
        tests = []
        for base in dict.fromkeys([BASE[arm], "plain"] + [a for a in ("beat", "both") if a in arms]):
            for m in ("original", "gap"):
                r = P.compare({t: P._sub(figs[t][arm][m], figs[t][base][m]) for t in ts}, fam)
                d = [x for x in r["per_task"].values() if x is not None]
                r["exact_lo"], r["exact_hi"] = exact_interval(d) if d else (None, None)
                tests.append(dict(r, arm=arm, base=base, metric=m,
                                  label="planned (T3)" if (arm, base, m) == ("beat_high", "plain_high", "original")
                                  else "descriptive"))
        half = P.compare({t: figs[t][arm]["sampling"] - 0.5 for t in ts}, fam)
        res[arm] = dict(complete=True, model=model, tasks=ts, arms=arms, figures=figs, counts=counts, refused=refused,
                        tests=tests, sampling_against_half=half,
                        tokens={a: P._mean([figs[t][a]["tokens_d"] for t in ts]) for a in arms},
                        cost={a: P._mean([figs[t][a]["cost_d"] for t in ts]) for a in arms})
    return res


def print_score(res):
    for arm, r in res.items():
        print(f"\n===== {NAMES[arm]}")
        if not r["complete"]:
            print(f"not complete: {len(r['missing'])} of {r['planned']} calls are neither usable nor refused nor "
                  "attempted twice; nothing is scored")
            continue
        ts, figs = r["tasks"], r["figures"]
        print(f"{r['model']}, {len(ts)} tasks; {r['refused']} of the arm's calls refused (counted as not original)")
        rows = [[t, NAMES[a], figs[t][a]["n"], figs[t][a]["original"], figs[t][a]["gap"], figs[t][a]["wrong"],
                 figs[t][a]["tokens_d"], figs[t][a]["cost_d"]] for t in ts for a in r["arms"]]
        rows += [["all tasks", NAMES[a], f"{r['counts'][a][0]} of {r['counts'][a][1]}",
                  P._mean([figs[t][a]["original"] for t in ts]), P._mean([figs[t][a]["gap"] for t in ts]),
                  P._mean([figs[t][a]["wrong"] for t in ts]), r["tokens"][a], r["cost"][a]] for a in r["arms"]]
        P.show(["task", "arm", "n / original", "original", "gap closed", "wrong", "tokens+drafts", "cost+drafts"], rows)
        print("the arm minus another arm, per task; exact sign-flip p; interval by inverting the exact test")
        P.show(["against", "measure", "tasks", "mean diff", "p", "min p", "95% interval", "label"],
               [[NAMES[x["base"]], P.METRIC_NAMES[x["metric"]], x["n"], x["mean"], x["p"], x["p_min"],
                 f"[{P.fmt(x['exact_lo'])}, {P.fmt(x['exact_hi'])}]", x["label"]] for x in r["tests"]])
        h = r["sampling_against_half"]
        print("against keeping the best of k plain replies (one half is level): "
              + ", ".join(f"{t} k={figs[t][arm]['k']} {figs[t][arm]['sampling']:.2f}" for t in ts)
              + f"; mean minus one half {P.fmt(h['mean'])}, p = {P.fmt(h['p'])}")


def test():
    cs = spec()
    assert len(cs) == 7 * N + 3 * N and len({c["id"] for c in cs}) == len(cs)
    assert {c["task"] for c in cs if c["model"] == "opus"} == set(OPUS_TASKS)
    assert not {c["id"] for c in cs} & {c["id"] for c in S.spec_batch() + S.spec_batch(optional=True)}
    plain = S.plain_index("batch")
    for c in cs:
        p, prior = prompt_for(c, plain)
        if c["arm"] == "beat_high":
            twin = S.prompt_for(dict(c, arm="beat"), plain)
            assert (p, prior) == twin and len(prior) == 3 and "beats all of them" in p and c["effort"] == "high"
            old = S.load("batch").get(f"s3-{c['task']}-sonnet-beat-{c['sample']}")
            assert old is None or old["prompt"] == p, c["id"]       # word for word the batch's beat prompt
        else:
            assert prior == [] and p == F.prompt(c["task"], None) and c["effort"] == "xhigh"
    lo, hi = exact_interval([0.75, 0.5, 0.75, 1.0, 0.25, 0.5, 0.0])
    assert lo is not None and lo < 0.3 and hi > 0.7
    assert exact_interval([0.2] * 7)[0] > 0.19
    print("study3follow: all checks passed")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["dry", "run", "status", "score", "test"])
    ap.add_argument("--model", choices=S.MODELS)
    ap.add_argument("--max-cost", type=float, default=0.0)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--json")
    a = ap.parse_args()
    if a.cmd == "dry":
        cs = spec()
        for arm in ARMS:
            mine = [c for c in cs if c["arm"] == arm]
            print(f"{NAMES[arm]}: {len(mine)} calls on {ARMS[arm][0]}: {', '.join(dict.fromkeys(c['task'] for c in mine))}")
        print("--- first prompt ---\n" + (prompt_for(cs[0], S.plain_index("batch"))[0] or "(needs drafts)"))
    elif a.cmd == "run":
        run((a.model,) if a.model else S.MODELS, a.max_cost, a.workers, a.limit)
    elif a.cmd == "status":
        status()
    elif a.cmd == "score":
        out = score()
        print_score(out)
        if a.json:
            json.dump(out, open(a.json, "w"), indent=1)
    else:
        test()
