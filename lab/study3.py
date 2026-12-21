"""The third study (study3-plan.md): the mechanisms for a better answer on new tasks in six families.

Tools are off and there is no cost cap on a call, as in lab/run.py and lab/confirm.py; the total is the stop.

  python3 -B lab/study3.py dry pilot                 # the calls and one prompt, no model call
  python3 -B lab/study3.py run pilot --model sonnet --max-cost 4
  python3 -B lab/study3.py run pilot --model opus --max-cost 12
  python3 -B lab/study3.py pilotscore                # which tasks are kept, by the rule in the plan
  python3 -B lab/study3.py dry price                 # after the pilot: the calls that price the arms
  python3 -B lab/study3.py dry batch                 # the batch on the kept tasks
  python3 -B lab/study3.py test                      # the statistics against known values, no model call

After the amendment of 15 December 2026 (study3-plan.md): Sonnet is run on the tasks the pilot's rule keeps on
Sonnet alone, Opus on the tasks it keeps on both models.

  python3 -B lab/study3.py tasks                     # the tasks per model
  python3 -B lab/study3.py run price --model sonnet --max-cost 6
  python3 -B lab/study3.py run batch --model sonnet --max-cost 20 --limit 100 --workers 3
  python3 -B lab/study3.py run batch --model sonnet --optional --max-cost 30
"""
import argparse
import itertools
import json
import os
import sys
import threading
from concurrent.futures import ThreadPoolExecutor

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import families as F  # noqa: E402
import run as R  # noqa: E402
from openlist import BEAT  # noqa: E402  (the skill's level 3 text, word for word)
from prompts import BOTH_GENERAL, MECHANISMS, SYSTEM  # noqa: E402  (level 4, and level 2 for a scored task)

MODELS = ("sonnet", "opus")
N_PILOT = 3                    # plain replies per task and model in the pilot
N_PLAIN, N_ARM = 8, 4          # the batch, per task and model
MAX_TASKS, MIN_TASKS = 12, 8
PILOT_CALL_LIMIT = 1.50        # a task with a dearer plain call, or a refused one, is dropped
FLOOR = {"opus": 1.0, "sonnet": 0.25}
PATH = {part: os.path.join(R.RESULTS, f"study3-{part}.jsonl") for part in ("pilot", "price", "batch")}

# arm -> (text placed between the task and its closing lines, effort flag, models)
ARMS = {
    "plain": (None, None, MODELS),
    "plain_high": (None, "high", MODELS),
    "keep": (MECHANISMS["keep_general"], None, ("opus",)),
    "beat": ("drafts", None, MODELS),
    "both": ("drafts", None, MODELS),
    "plain_xhigh": (None, "xhigh", MODELS),      # the optional part
}
N_XHIGH = {"sonnet": 2, "opus": 1}
XHIGH_MODELS = ("sonnet",)     # the amendment: effort xhigh is priced, and its optional part run, on Sonnet only
CALL_TIMEOUT = 3600            # seconds, for the pricing calls and the batch; the pilot ran with run.py's 1800
R_TIMEOUT = {"pilot": 1800, "price": CALL_TIMEOUT}
LIMIT_WORDS = ("usage limit", "rate limit", "limit reached", "hit your limit", "session limit", "weekly limit")


def usable(r):
    rep = r.get("reply") or {}
    return isinstance(rep.get("result"), str) and not rep.get("is_error")


def _error_text(r):
    rep = r.get("reply") or {}
    return " ".join(str(rep.get(k) or "") for k in ("result", "stderr", "stdout", "subtype", "stop_reason"))[:4000].lower()


def limit_hit(r):
    """The subscription's limit stopped the call. Such a call is not an attempt: the run stops and it is run later."""
    rep = r.get("reply") or {}
    return not usable(r) and (rep.get("api_error_status") == 429 or any(w in _error_text(r) for w in LIMIT_WORDS))


def refused(r):
    """The safety check refused the call. It is not run again (study3-plan.md, "Rules for the run")."""
    text = _error_text(r)
    return bool(r.get("reply")) and not usable(r) and not limit_hit(r) and (
        "refus" in text or "usage policy" in text or "safeguard" in text)


def open_calls(calls, done, tries):
    """The calls still to run: no usable reply, not refused, and not yet run twice. A call that failed or timed
    out is run once more and a refused one is not (study3-plan.md, "Rules for the run")."""
    return [c for c in calls if tries.get(c["id"], 0) < 2
            and not (c["id"] in done and (usable(done[c["id"]]) or refused(done[c["id"]])))]


def records(part):
    """Every call made, in order, without the calls the subscription's limit stopped."""
    if not os.path.exists(PATH[part]):
        return []
    return [r for r in map(json.loads, open(PATH[part])) if not r.get("limit_hit")]


def load(part):
    out = {}
    for r in records(part):
        if r["id"] not in out or not usable(out[r["id"]]):   # the reply if there is one, or else the last run
            out[r["id"]] = r
    return out


def attempts(part):
    n = {}
    for r in records(part):
        n[r["id"]] = n.get(r["id"], 0) + 1
    return n


def cost(rs):
    return sum(((r.get("reply") or {}).get("total_cost_usd") or 0) for r in rs)


def out_tokens(r):
    return sum((m.get("outputTokens") or 0) for m in ((r.get("reply") or {}).get("modelUsage") or {}).values())


def spec_pilot():
    return [dict(id=f"s3p-{task}-{model}-plain-{s}", part="pilot", task=task, model=model, arm="plain", sample=s)
            for model in MODELS for task in F.TASKS for s in range(N_PILOT)]


# ------------------------------------------------------------------ the pilot's rule

def pilot_table():
    """Per task and model: the best right value per case over the pilot's plain replies, and the dearest call."""
    done = load("pilot")
    table = {}
    for task, t in F.TASKS.items():
        for model in MODELS:
            rs = [r for r in done.values() if r["task"] == task and r["model"] == model]
            best = {c: None for c in t["cases"]}
            right_cases = []
            for r in rs:
                if not usable(r):
                    continue
                values, _ = F.judge_reply(task, r["reply"]["result"])
                right_cases.append(sum(v is not None for v in values.values()))
                for c, v in values.items():
                    if v is not None and (best[c] is None or t["sense"] * v > t["sense"] * best[c]):
                        best[c] = v
            table[(task, model)] = dict(n=len(rs), unusable=sum(not usable(r) for r in rs), best=best,
                                        right_cases=right_cases, dearest=max([cost([r]) for r in rs] or [0]),
                                        cost=cost(rs), tokens=[out_tokens(r) for r in rs])
    return table


def has_room(t, case, value):
    return value is None or t["sense"] * (t["best"][case] - value) > F.EPS


def kept_tasks(table=None, models=MODELS):
    """The rule of study3-plan.md, applied to the pilot. A task is kept if, on each model: every pilot call gave a
    reply and none cost more than the limit; some reply was right in at least two cases; and in at least two
    cases the best right value is short of the best known. `models` reads the rule on those models only."""
    table = table or pilot_table()
    kept, why = [], {}
    for task, t in F.TASKS.items():
        reasons = []
        for model in models:
            row = table[(task, model)]
            if row["n"] < N_PILOT:
                reasons.append(f"{model}: only {row['n']} of {N_PILOT} pilot calls made")
                continue
            if row["unusable"]:
                reasons.append(f"{model}: {row['unusable']} call(s) with no reply")
            if row["dearest"] > PILOT_CALL_LIMIT:
                reasons.append(f"{model}: a plain call cost ${row['dearest']:.2f}")
            if max(row["right_cases"] or [0]) < 2:
                reasons.append(f"{model}: no reply was right in two cases")
            if sum(has_room(t, c, v) and v is not None for c, v in row["best"].items()) < 2:
                reasons.append(f"{model}: fewer than two cases with a right answer short of the best known")
        why[task] = reasons
        if not reasons:
            kept.append(task)
    return kept[:MAX_TASKS], why


def tasks_by_model(table=None):
    """The amendment of 15 December 2026: Sonnet is run on the tasks the rule keeps on Sonnet alone (option b),
    Opus on the tasks it keeps on both models (option c). The rule itself is unchanged."""
    table = table or pilot_table()
    return {"sonnet": kept_tasks(table, ("sonnet",))[0], "opus": kept_tasks(table)[0]}


def pilotscore():
    table = pilot_table()
    kept, why = kept_tasks(table)
    for task, t in F.TASKS.items():
        print(f"{task} ({t['family']}): best known " + ", ".join(f"{c} {_fmt(t['best'][c])}" for c in t["cases"]))
        for model in MODELS:
            row = table[(task, model)]
            print(f"  {model:6s} calls {row['n']}, no reply {row['unusable']}, right cases per reply {row['right_cases']}, "
                  f"best " + ", ".join(f"{c} {_fmt(v)}" for c, v in row["best"].items())
                  + f", dearest ${row['dearest']:.2f}, median output tokens {_median(row['tokens'])}")
        print("  kept" if task in kept else "  dropped: " + "; ".join(why[task]))
    print(f"kept {len(kept)} of {len(F.TASKS)}: {kept}; the batch needs at least {MIN_TASKS}")
    print(f"pilot cost ${cost(load('pilot').values()):.2f}")


def _fmt(v):
    return "none" if v is None else (f"{v:.4f}" if isinstance(v, float) else str(v))


def _median(xs):
    xs = sorted(xs)
    return xs[len(xs) // 2] if xs else None


# ------------------------------------------------------------------ the batch and the pricing calls

def spec_batch(tasks=None, optional=False):
    """`tasks` is a list (the same tasks on both models) or a dict of model -> tasks; by default, the amendment's
    tasks per model. The optional part (effort xhigh) is given apart."""
    tasks = tasks_by_model() if tasks is None else tasks
    per_model = tasks if isinstance(tasks, dict) else {m: tasks for m in MODELS}
    calls = []
    for model in MODELS:
        for task in per_model.get(model, []):
            for arm, (_, effort, models) in ARMS.items():
                if model not in models or (arm == "plain_xhigh") != optional:
                    continue
                if optional and model not in XHIGH_MODELS:
                    continue
                n = N_PLAIN if arm == "plain" else N_XHIGH[model] if arm == "plain_xhigh" else N_ARM
                calls += [dict(id=f"s3-{task}-{model}-{arm}-{s}", part="batch", task=task, model=model, arm=arm,
                               effort=effort, sample=s) for s in range(n)]
    return calls


def spec_price(table=None):
    """As amended on 15 December 2026: one call per arm on each model's three dearest tasks, by its own plain
    pilot calls, and on Sonnet one call at effort xhigh on the dearest. The pilot's three plain replies are the
    drafts. The replies are not scored until the batch is complete."""
    table = table or pilot_table()
    calls = []
    for model, tasks in tasks_by_model(table).items():
        dear = sorted(tasks, key=lambda k: -table[(k, model)]["cost"])[:3]
        for i, task in enumerate(dear):
            for arm, (_, effort, models) in ARMS.items():
                if arm == "plain" or model not in models:
                    continue
                if arm == "plain_xhigh" and (i > 0 or model not in XHIGH_MODELS):
                    continue
                calls.append(dict(id=f"s3c-{task}-{model}-{arm}-0", part="price", task=task, model=model, arm=arm,
                                  effort=effort, sample=0))
    return calls


def draft_block(r):
    return "\n".join("CLAIM: " + c for c in F.claims(r["reply"]["result"]))


def drafts_for(c, plain, n_plain):
    """Plain replies s, s+1, s+2 of the same task and model as they came, counting round; the `both` arm starts
    four further on, so the two arms are shown different drafts. Nothing reads or picks them first."""
    start = c["sample"] + (4 if c["arm"] == "both" else 0)
    picked, i = [], start
    while len(picked) < 3 and i < start + n_plain:
        r = plain.get((c["task"], c["model"], i % n_plain))
        if r is not None and usable(r) and draft_block(r):
            picked.append(r)
        i += 1
    return picked


def prompt_for(c, plain=None, n_plain=N_PLAIN):
    text = ARMS[c["arm"]][0]
    if text != "drafts":
        return F.prompt(c["task"], text), []
    d = drafts_for(c, plain or {}, n_plain)
    if len(d) < 3:
        return None, []
    template = BEAT if c["arm"] == "beat" else BOTH_GENERAL
    blocks = dict(d1=draft_block(d[0]), d2=draft_block(d[1]), d3=draft_block(d[2]))
    return F.prompt(c["task"], template.format(**blocks)), [r["id"] for r in d]


def plain_index(part):
    return {(r["task"], r["model"], r["sample"]): r for r in load(part).values() if r["arm"] == "plain"}


def run(part, models, max_cost):
    """The pilot and the pricing step, one call at a time."""
    if os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY is set. This project only uses the subscription. Unset it and rerun.")
    calls = {"pilot": spec_pilot, "price": spec_price}[part]()
    done = load(part)
    spent = cost(records(part))
    print(f"{part}: spent so far ${spent:.2f}, cap ${max_cost}")
    plain, n_plain = (plain_index("pilot"), N_PILOT) if part == "price" else ({}, 0)
    dear = {r["task"] for r in done.values() if cost([r]) > PILOT_CALL_LIMIT}
    for c in calls:
        if c["model"] not in models or (c["id"] in done and usable(done[c["id"]])):
            continue
        if part == "pilot" and c["task"] in dear:
            # added during the pilot (study3-plan.md, "The pilot as run"): a task with a call over the limit is
            # already dropped by the rule, so no more is spent on it
            print(f"not started: {c['id']} (the task is already dropped: a call cost over ${PILOT_CALL_LIMIT})")
            continue
        if spent + FLOOR[c["model"]] > max_cost:
            print(f"not started: {c['id']} (spent ${spent:.2f}, cap ${max_cost})")
            continue
        prompt, prior = prompt_for(c, plain, n_plain)
        if prompt is None:
            print(f"not started: {c['id']} (fewer than three drafts)")
            continue
        reply = R.call_claude(c["model"], prompt, c.get("effort"), R_TIMEOUT[part])
        rec = dict(c, prompt=prompt, prior_ids=prior, reply=reply, system=SYSTEM)
        if limit_hit(rec):
            rec["limit_hit"] = True
        with open(PATH[part], "a") as f:
            f.write(json.dumps(rec) + "\n")
        spent += reply.get("total_cost_usd") or 0
        if (reply.get("total_cost_usd") or 0) > PILOT_CALL_LIMIT:
            dear.add(c["task"])
        print(f"{c['id']}: ${reply.get('total_cost_usd') or 0:.3f}, {reply.get('wall_seconds')}s, "
              f"error {reply.get('is_error')}", flush=True)
        if rec.get("limit_hit"):
            print("stopped: the subscription's limit was reached; that call is not counted as run")
            break
    print(f"spent ${spent:.2f}")


def run_batch(models, max_cost, workers=3, limit=0, optional=False, only=None):
    """The batch: the plain replies first, then the other arms of every task and model whose plain replies are
    complete. `limit` is the most calls started in one run (a part of the batch); the cap is on the whole file.
    The run stops at the subscription's limit and after three failed calls in a row."""
    if os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY is set. This project only uses the subscription. Unset it and rerun.")
    before = records("batch")
    state = dict(spent=cost(before), started=0, fails=0, stop=None,
                 dearest={m: max([cost([r]) for r in before if r["model"] == m] or [0.0]) for m in MODELS})
    flying, lock = [], threading.Lock()
    print(f"batch: spent so far ${state['spent']:.2f}, cap ${max_cost}")

    def one(c, plain):
        prompt, prior = prompt_for(c, plain)
        if prompt is None:
            return "fewer than three drafts"
        with lock:
            if state["stop"]:
                return state["stop"]
            if limit and state["started"] >= limit:
                return "the size of this part"
            price = lambda m: max(state["dearest"][m], FLOOR[m])
            if state["spent"] + sum(price(m) for m in flying + [c["model"]]) > max_cost:
                return "the cost cap"
            flying.append(c["model"])
            state["started"] += 1
        try:
            reply = R.call_claude(c["model"], prompt, c.get("effort"), CALL_TIMEOUT)
        finally:
            with lock:
                flying.remove(c["model"])
        rec = dict(c, prompt=prompt, prior_ids=prior, reply=reply, system=SYSTEM)
        paid = reply.get("total_cost_usd") or 0
        with lock:
            if limit_hit(rec):
                rec["limit_hit"] = True
                state["stop"] = "the subscription's limit"
            state["fails"] = 0 if usable(rec) else state["fails"] + 1
            if state["fails"] >= 3 and not state["stop"]:
                state["stop"] = "three failed calls in a row"
            state["spent"] += paid
            state["dearest"][c["model"]] = max(state["dearest"][c["model"]], paid)
            with open(PATH["batch"], "a") as f:
                f.write(json.dumps(rec) + "\n")
            print(f"{c['id']}: ${paid:.3f}, {reply.get('wall_seconds')}s, "
                  f"{'reply' if usable(rec) else 'limit' if rec.get('limit_hit') else 'refused' if refused(rec) else 'failed'}",
                  flush=True)
        return rec

    for stage in (("optional",) if optional else ("plain", "arms")):
        done, tries = load("batch"), attempts("batch")
        mine = [c for c in spec_batch() if c["model"] in models]
        if only:  # one task's calls, when a part of the batch is agreed task by task
            mine = [c for c in mine if c["task"] == only]
        calls = [c for c in spec_batch(optional=True) if c["model"] in models and (not only or c["task"] == only)] \
            if optional else \
            [c for c in mine if (c["arm"] == "plain") == (stage == "plain")]
        todo = open_calls(calls, done, tries)
        if stage == "arms":
            waiting = {(c["task"], c["model"]) for c in open_calls([c for c in mine if c["arm"] == "plain"], done, tries)}
            if waiting:
                print(f"plain replies not complete for {sorted(waiting)}: their other arms wait")
            todo = [c for c in todo if (c["task"], c["model"]) not in waiting]
        plain = plain_index("batch")
        with ThreadPoolExecutor(max(1, workers)) as ex:
            outs = list(ex.map(lambda c: one(c, plain), todo))
        ran = [o for o in outs if isinstance(o, dict)]
        why = sorted({o for o in outs if isinstance(o, str)})
        print(f"{stage}: {len(ran)} of {len(todo)} calls run, {sum(usable(r) for r in ran)} with a reply, "
              f"{sum(refused(r) for r in ran)} refused, spent ${state['spent']:.2f}", flush=True)
        if why:
            print(f"not started: {len(outs) - len(ran)} calls ({'; '.join(why)})")
            break
    left = open_calls([c for c in spec_batch() if c["model"] in models], load("batch"), attempts("batch"))
    print(f"still to run for {'/'.join(models)}: {len(left)} of the batch's calls; spent ${state['spent']:.2f}")


def show_tasks():
    table = pilot_table()
    by, why = tasks_by_model(table), {m: kept_tasks(table, (m,))[1] for m in MODELS}
    for model in MODELS:
        fams = sorted({F.TASKS[k]["family"][0] for k in by[model]})
        print(f"{model}: {len(by[model])} tasks in {len(fams)} families ({', '.join(fams)}): {', '.join(by[model])}")
    for task in F.TASKS:
        notes = [n for m in MODELS for n in why[m][task]]
        print(f"  {task:10s} sonnet {'yes' if task in by['sonnet'] else 'no ':3s} opus {'yes' if task in by['opus'] else 'no ':3s} "
              + "; ".join(notes))


def dry(part):
    if part == "pilot":
        calls = spec_pilot()
    elif part == "price":
        calls = spec_price()
    else:
        tasks = tasks_by_model() if load("pilot") else list(F.TASKS)
        calls = spec_batch(tasks) + spec_batch(tasks, optional=True)
    by, per_model = {}, {}
    for c in calls:
        by[(c["model"], c["arm"])] = by.get((c["model"], c["arm"]), 0) + 1
        per_model.setdefault(c["model"], set()).add(c["task"])
    print(f"{part}: {len(calls)} calls" + (" (the optional part, plain_xhigh, included)" if part == "batch" else ""))
    for model in MODELS:
        if model in per_model:
            n = sum(v for k, v in by.items() if k[0] == model)
            print(f"  {model}: {n} calls on {len(per_model[model])} tasks: {', '.join(sorted(per_model[model]))}")
    for k, v in sorted(by.items()):
        print(f"  {k[0]:6s} {k[1]:12s} {v}")
    if calls:
        print("--- first prompt ---\n" + (prompt_for(calls[0])[0] or "(needs drafts)"))


# ------------------------------------------------------------------ the statistics of the plan

def original(task, values, plain_values):
    """A reply is original if, in some case, it has a right answer strictly better than every right answer for
    that case in the plain replies given."""
    t = F.TASKS[task]
    for c in t["cases"]:
        v = values.get(c)
        if v is None:
            continue
        others = [p[c] for p in plain_values if p.get(c) is not None]
        if all(t["sense"] * (v - o) > F.EPS for o in others):
            return True
    return False


def gap_closed(task, values, plain_values):
    """Mean over the cases with room of the share of the gap between the best plain answer and the best known
    that the reply closes: 0 for a wrong answer or one no better than the best plain answer."""
    t, shares = F.TASKS[task], []
    for c in t["cases"]:
        others = [t["sense"] * p[c] for p in plain_values if p.get(c) is not None]
        top = t["sense"] * t["best"][c]
        if not others or top - max(others) <= F.EPS:
            continue
        v = values.get(c)
        shares.append(0.0 if v is None else max(0.0, (t["sense"] * v - max(others)) / (top - max(others))))
    return sum(shares) / len(shares) if shares else None


def superiority(task, values, plain_values, k=1):
    """Mean over cases of P(the reply's answer beats the best of k plain replies) + half P(tie), over every choice
    of k plain replies. A wrong or missing answer loses to a right one and ties with a wrong one."""
    t, per_case = F.TASKS[task], []
    key = lambda v: float("-inf") if v is None else t["sense"] * v
    for c in t["cases"]:
        mine, wins, n = key(values.get(c)), 0.0, 0
        for combo in itertools.combinations(plain_values, k):
            top = max(key(p.get(c)) for p in combo)
            wins += 1.0 if mine > top + F.EPS else 0.5 if abs(mine - top) <= F.EPS or mine == top else 0.0
            n += 1
        per_case.append(wins / n)
    return sum(per_case) / len(per_case)


def signflip(diffs):
    """Exact two-sided sign-flip test of mean zero over tasks."""
    obs, n, hits = abs(sum(diffs)), len(diffs), 0
    for signs in itertools.product((1, -1), repeat=n):
        hits += abs(sum(s * d for s, d in zip(signs, diffs))) >= obs - 1e-12
    return hits / 2 ** n


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    out, running = [None] * len(ps), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        out[i] = running
    return out


def test():
    F.test()
    assert abs(signflip([1, 1, 1, 1, 1, 1, 1, 1]) - 2 / 256) < 1e-12
    assert signflip([0.5, -0.5]) == 1.0 and abs(signflip([1, 1, 1, 1, 1, 1]) - 2 / 64) < 1e-12
    assert holm([0.01, 0.04, 0.03]) == [0.03, 0.06, 0.06]
    plain = [{"N=50": 8, "N=100": 11, "N=200": 14}, {"N=50": 8, "N=100": None, "N=200": 13}]
    assert original("sidon", {"N=50": 9, "N=100": 11, "N=200": None}, plain)
    assert not original("sidon", {"N=50": 8, "N=100": 11, "N=200": 14}, plain)
    assert abs(gap_closed("sidon", {"N=50": 9, "N=100": 11, "N=200": 15}, plain) - (1 + 0 + 1 / 3) / 3) < 1e-12
    assert abs(superiority("sidon", {"N=50": 8, "N=100": 11, "N=200": 14}, plain) - (0.5 + 0.75 + 0.75) / 3) < 1e-12
    assert superiority("sidon", {"N=50": 9, "N=100": 12, "N=200": 15}, plain, k=2) == 1.0
    small = [{"n=7": 64, "n=8": 128, "n=9": 256}]
    assert original("subsetsum", {"n=7": 44, "n=8": None, "n=9": 256}, small)       # smaller is better there
    assert abs(gap_closed("subsetsum", {"n=7": 44, "n=8": 128, "n=9": None}, small) - 1 / 3) < 1e-12
    assert len(spec_pilot()) == 2 * 12 * N_PILOT
    full = spec_batch(list(F.TASKS))
    assert len(full) == 12 * (2 * (N_PLAIN + 3 * N_ARM) + N_ARM) and len(spec_batch(list(F.TASKS), True)) == 24
    split = spec_batch({"sonnet": ["sidon", "snake"], "opus": ["snake"]})
    assert len(split) == 2 * (N_PLAIN + 3 * N_ARM) + (N_PLAIN + 4 * N_ARM)
    assert not any(c["arm"] == "keep" and c["model"] == "sonnet" for c in split)
    assert [c["model"] for c in spec_batch({"sonnet": ["sidon"], "opus": ["sidon"]}, True)] == ["sonnet"] * 2
    ok = dict(reply=dict(result="CLAIM: x", is_error=False))
    no = dict(reply=dict(result="API Error: Opus 5.5's safeguards flagged this message", is_error=True, stop_reason="refusal"))
    late = dict(reply=dict(is_error=True, result=None, stderr="timed out after 3600s"))
    full_up = dict(reply=dict(is_error=True, result="You've hit your session limit, resets 3pm"))
    assert usable(ok) and not refused(ok) and refused(no) and not refused(late) and not limit_hit(late)
    assert limit_hit(full_up) and not refused(full_up) and not limit_hit(no) and not limit_hit(ok)
    four = [dict(id=i) for i in "abcde"]
    assert [c["id"] for c in open_calls(four, dict(a=ok, b=no, c=late, d=late), dict(a=1, b=1, c=1, d=2))] == ["c", "e"]
    for arm in ("plain", "plain_high", "keep"):
        assert prompt_for(dict(task="sidon", model="opus", arm=arm, sample=0))[0].startswith("The objects are")
    fake = {("sidon", "opus", s): dict(id=f"x{s}", reply=dict(result=f"CLAIM: N=50: 1, 2, {4 + s}")) for s in range(8)}
    p, ids = prompt_for(dict(task="sidon", model="opus", arm="beat", sample=1), fake)
    assert ids == ["x1", "x2", "x3"] and "Attempt 3:\nCLAIM: N=50: 1, 2, 7" in p and "beats all of them" in p
    p, ids = prompt_for(dict(task="sidon", model="opus", arm="both", sample=1), fake)
    assert ids == ["x5", "x6", "x7"] and "improve on it at least five times" in p
    print("study3: all checks passed")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["dry", "run", "pilotscore", "tasks", "test"])
    ap.add_argument("part", nargs="?", default="pilot", choices=["pilot", "price", "batch"])
    ap.add_argument("--model", choices=MODELS)
    ap.add_argument("--max-cost", type=float, default=0.0)
    ap.add_argument("--workers", type=int, default=3, help="batch only: calls at a time")
    ap.add_argument("--limit", type=int, default=0, help="batch only: the most calls started in this run")
    ap.add_argument("--optional", action="store_true", help="batch only: the optional part (effort xhigh)")
    ap.add_argument("--task", help="batch only: run this task's calls only")
    a = ap.parse_args()
    if a.cmd == "dry":
        dry(a.part)
    elif a.cmd == "run" and a.part == "batch":
        run_batch((a.model,) if a.model else MODELS, a.max_cost, a.workers, a.limit, a.optional, a.task)
    elif a.cmd == "run":
        run(a.part, (a.model,) if a.model else MODELS, a.max_cost)
    elif a.cmd == "tasks":
        show_tasks()
    elif a.cmd == "pilotscore":
        pilotscore()
    else:
        test()
