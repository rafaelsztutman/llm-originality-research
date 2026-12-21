"""Run a batch of model calls through `claude -p` on the subscription.

Never uses an API key: the run stops if ANTHROPIC_API_KEY is set, and the
variable is removed from the child environment as well. Tools are off, so the
model cannot write a program to search for answers.

Usage:
  python3 lab/run.py batch2 --dry-run
  python3 lab/run.py batch2
"""
import argparse
import threading
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from claims import extract_claims  # noqa: E402
from prompts import (BOTH_GENERAL, DISAGREE_INTRO, DISAGREE_OUTRO, FORBID_INTRO, FORBID_OUTRO, LOOP_INTRO, LOOP_KEEP,
                     LOOP_OUTRO, MECHANISMS, POP_INTRO, POP_OUTRO, POP_WIDE, RELAY_USE, SYSTEM,  # noqa: E402
                     build_angle_prompt, build_prompt)
from score import judge, target_values  # noqa: E402
from worlds import WORLDS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS = os.path.join(ROOT, "results")
K = 3  # claims per call, the same in every condition

TASKS = {  # world -> (target, direction)
    "integers": ("d", "<="),
    "tictactoe": ("good", "<="),
    "integers_rule": ("miss", "<="),     # transfer task: conditions scored by coverage (decision 8)
    "tictactoe_rule": ("miss", "<="),
    "ap_free": ("size", ">="),           # decision 10: constructions, larger is better
    "routing": ("ratio", ">="),
    "permutations": ("lis", "<="),       # confirming batch (9 December 2026): two worlds no mechanism has run on
    "graphs": ("alpha", "<="),
}
CELLS = [(w, m) for w in ("integers", "tictactoe") for m in ("sonnet", "opus")]
# Conditions that take two model calls per answer.
TWO_CALLS = {"blind_relay"}


def _spec(prefix, arms, worlds=("integers", "tictactoe"), models=("sonnet", "opus")):
    """arms: (condition, mechanism text key, effort flag, first sample number, answers per cell)."""
    calls = []
    for world, model in [(w, m) for w in worlds for m in models]:
        for cond, mech, effort, first, n in arms:
            for s in range(first, first + n):
                calls.append(dict(id=f"{prefix}-{world}-{model}-{cond}-{s}", world=world, model=model,
                                  condition=cond, mechanism=mech, effort=effort, sample=s))
    return calls


def spec_smoke():
    return [dict(id=f"smoke-{m}", world="integers", model=m, condition="plain", mechanism="plain",
                 effort=None, sample=0) for m in ("sonnet", "opus")]


def spec_batch1():
    """12 plain + 6 weakest_case + 6 name_and_avoid per cell = 96 calls."""
    return _spec("b1", [("plain", "plain", None, 0, 12), ("weakest_case", "weakest_case", None, 0, 6),
                        ("name_and_avoid", "name_and_avoid", None, 0, 6)])


def spec_batch2():
    """Shared control for thinking length, plus three mechanisms. 24 calls per cell = 96."""
    return _spec("b2", [("plain_xhigh", "plain", "xhigh", 0, 6),
                        ("overshoot_retreat", "overshoot_retreat", None, 0, 6),
                        ("unused_givens", "unused_givens", None, 0, 6),
                        ("surprise_first", "surprise_first", None, 0, 6)])


def spec_batch3():
    """Four single-call mechanisms. 24 calls per cell = 96."""
    return _spec("b3", [("successor", "successor", None, 0, 6),
                        ("method_one_call", "method_one_call", None, 0, 6),
                        ("long_shot", "long_shot", None, 0, 6),
                        ("idea_quota", "idea_quota", None, 0, 6)])


def spec_batch4():
    """The two arrangements. Blind relay takes two calls per answer; the checker loop reuses
    batch 1's plain replies as its first round. 18 calls per cell = 72."""
    return _spec("b4", [("blind_relay", None, None, 0, 6), ("checker_loop", None, None, 0, 6),
                        ("keep_going", "keep_going", None, 0, 6), ("fact_by_fact", "fact_by_fact", None, 0, 6)])


def spec_batch5():
    """Decision 7: confirm keep going, a length-matched control, keep going with licensed long shot,
    and keep going as the reply to the checker's report (same batch 1 starting answers as batch 4).
    24 answers per cell = 96 calls."""
    calls = _spec("b5", [("keep_going", "keep_going", None, 6, 6), ("keep_long_shot", "keep_long_shot", None, 0, 6),
                         ("long_reasoning", None, None, 0, 6), ("checker_keep", None, None, 0, 6)])
    for c in calls:
        if c["condition"] == "long_reasoning":
            c["mechanism"] = f"long_reasoning_{c['model']}"
    return calls


def _per_model(calls, cond, key):
    for c in calls:
        if c["condition"] == cond:
            c["mechanism"] = f"{key}_{c['model']}"
    return calls


def spec_pilot6():
    """Two calls: does the reworded length control get past the safety filter, and how long is it?"""
    calls = [c for c in _spec("p6", [("long_control", None, None, 0, 1)]) if c["world"] == "integers"]
    return _per_model(calls, "long_control", "long_control")


def spec_batch6():
    """Thinking-length control (plain prompt at --effort high, since both worded length controls were refused
    by the safety filter), keep_long_shot confirming, keep going with different-idea quota.
    18 answers per cell = 72 calls."""
    return _spec("b6", [("plain_high", "plain", "high", 0, 6), ("keep_long_shot", "keep_long_shot", None, 6, 6),
                        ("keep_idea_quota", "keep_idea_quota", None, 0, 6)])


def spec_batch7a():
    """Keep going with long shot at --effort low: the mechanism text with less thinking. 6 per cell = 24."""
    return _spec("b7a", [("keep_long_shot_low", "keep_long_shot", "low", 0, 6)])


def spec_batch8():
    """Two rewordings of keep_long_shot in the bound worlds. 12 per cell = 48 calls."""
    return _spec("b8", [("keep_long_shot_a", "keep_long_shot_a", None, 0, 6),
                        ("keep_long_shot_b", "keep_long_shot_b", None, 0, 6)])


def spec_batch9():
    """Sonnet only: does the text add beyond length? Keep going with long shot at low effort against plain
    at high effort, similar reply lengths. 6 more of each per world (samples 6-11) = 24 calls."""
    return _spec("b9", [("keep_long_shot_low", "keep_long_shot", "low", 6, 6), ("plain_high", "plain", "high", 6, 6)],
                 models=("sonnet",))


def spec_batch10():
    """A larger plain pool: 12 more plain answers per cell (samples 12-23) = 48 calls."""
    return _spec("b10", [("plain", "plain", None, 12, 12)])


SCREEN11 = [("brainstorm_select", "brainstorm_select", None), ("verbalized", "verbalized", None),
            ("originality_cue", "originality_cue", None), ("principle_first", "principle_first", None),
            ("population", None, None), ("show_forbid", None, None), ("disagree", None, None),
            ("keep_long_shot_high", "keep_long_shot", "high")]
PRIOR_ARMS = {"population", "show_forbid", "disagree", "population_keep", "population_r2", "population_ho", "population_wide", "population_ls", "both_general"}


def spec_pilot11():
    """Keep going with long shot at --effort high, Opus, one call per bound world: cost check."""
    return _spec("p11", [("keep_long_shot_high", "keep_long_shot", "high", 0, 1)], models=("opus",))


def spec_batch11():
    """Decision 9 screen: eight strong options never tested, 3 answers per cell. Keep going with long shot at
    high effort runs on Sonnet only: pilot 11 measured $0.66 and $1.67 per Opus call. 90 calls."""
    calls = _spec("b11", [(c, m, e, 0, 3) for c, m, e in SCREEN11 if c != "keep_long_shot_high"])
    return calls + _spec("b11", [("keep_long_shot_high", "keep_long_shot", "high", 0, 3)], models=("sonnet",))


def spec_batch12():
    """Population loop confirmed (samples 3-8 per cell) and combined with keep going plus long shot
    (samples 0-5 per cell). 48 calls."""
    return _spec("b12", [("population", None, None, 3, 6), ("population_keep", None, None, 0, 6)])


def spec_batch13():
    """Iterated population, round 2: shown the best claims from plain plus every population answer of
    batches 11 and 12 (both arms), six per cell on the bound worlds. 24 calls."""
    return _spec("b13", [("population_r2", None, None, 0, 6)])


def spec_pilot13():
    """Population loop on the rule worlds (shown the best batch 7b plain conditions), one per cell. 4 calls."""
    return _spec("p13", [("population", None, None, 0, 1)], worlds=RULE_WORLDS)


def spec_batch14():
    """Held-out population loop (shown the best batch 1 plain claims only, scored against the batch 10 plain
    answers), and the population loop on the rule worlds (samples 1 to 6; pilot 13 was sample 0). 48 calls."""
    return (_spec("b14", [("population_ho", None, None, 0, 6)])
            + _spec("b14", [("population", None, None, 1, 6)], worlds=RULE_WORLDS))


POP15 = ("population_wide", "population_ls")


def spec_pilot15():
    """Width variants of the population loop, one Opus tic-tac-toe call each (the dearest cell). 2 calls."""
    return _spec("p15", [(a, None, None, 0, 1) for a in POP15], worlds=("tictactoe",), models=("opus",))


def spec_batch15():
    """Width variants of the population loop, 6 per cell on the bound worlds. 48 calls."""
    return _spec("b15", [(a, None, None, 0, 6) for a in POP15])


def spec_batch17():
    """Decision 10: keep going with licensed long shot at 50% and 30%, 6 per cell on the bound worlds. 48 calls."""
    return _spec("b17", [(f"keep_long_shot_{p}", f"keep_long_shot_{p}", None, 0, 6) for p in (50, 30)])


CONSTRUCT_WORLDS = ("ap_free", "routing")


def spec_pilot16():
    """Decision 10 pilot: plain and keep going with long shot, one per construction world and model. 8 calls."""
    return _spec("p16", [("plain", "plain", None, 0, 1), ("keep_long_shot", "keep_long_shot", None, 0, 1)],
                 worlds=CONSTRUCT_WORLDS)


# Batch 16 (decision 10): sets without 3-term progressions only. Step 0 and step 1 run first (batch16a);
# step 2 (batch16b) builds on step 1's plain answers. Pilot 16's plain answer is sample 0, so plain here is 1-12.
OPUS_KEEP_OK = False  # set False if both step 0 calls are refused again


def spec_batch16a():
    """Step 0: Opus keep going with long shot twice (refusal check). Step 1: 12 plain answers per model. 26 calls."""
    return (_spec("b16", [("keep_long_shot", "keep_long_shot", None, 0, 2)], worlds=("ap_free",), models=("opus",))
            + _spec("b16", [("plain", "plain", None, 1, 12)], worlds=("ap_free",)))


def spec_batch16b():
    """Step 2: per model, 6 each of the population loop, keep going with long shot, and the checker's report
    followed by keep going (each starting from the model's own plain answer, samples 1-6). 36 calls."""
    calls = _spec("b16", [("population", None, None, 0, 6), ("checker_keep", None, None, 1, 6)], worlds=("ap_free",))
    calls += _spec("b16", [("keep_long_shot", "keep_long_shot", None, 1, 6)], worlds=("ap_free",), models=("sonnet",))
    if OPUS_KEEP_OK:
        calls += _spec("b16", [("keep_long_shot", "keep_long_shot", None, 2, 6)], worlds=("ap_free",), models=("opus",))
    else:   # the checker's report alone on Opus
        for c in calls:
            if c["model"] == "opus" and c["condition"] == "checker_keep":
                c.update(condition="checker_loop", id=c["id"].replace("checker_keep", "checker_loop"))
    return calls


def spec_batch20b():
    """Decision 13 run 2: critic_final and critic_written, 6 per cell, both worlds and models. 48 calls,
    the 4 of pilot 20b included (same ids; results/batch20b.jsonl starts as a copy of pilot20b.jsonl)."""
    return _spec("p20b", [("critic_final", "critic_final", None, 0, 6), ("critic_written", "critic_written", None, 0, 6)])


def spec_pilot20b():
    """Decision 13 run 2 pilot: critic_final and critic_written on tic-tac-toe, one per model. 4 calls."""
    return _spec("p20b", [("critic_final", "critic_final", None, 0, 1), ("critic_written", "critic_written", None, 0, 1)],
                 worlds=("tictactoe",))


def spec_batch21():
    """Review round 2, step 3: the skill's general texts on the bound tasks. keep_general (level 1, final answer
    only) and both_general (level 4), 6 per cell, both worlds and models. 48 calls, the 4 of pilot 21 included
    (same ids; results/batch21.jsonl starts as a copy of pilot21.jsonl)."""
    return _spec("p21", [("keep_general", "keep_general", None, 0, 6), ("both_general", None, None, 0, 6)])


def spec_batch22():
    """The bare "unusual" instruction on both bound tasks, 6 per model and task. 24 calls."""
    return _spec("b22", [("unusual", "unusual", None, 0, 6)])


def spec_pilot21():
    """Pilot for batch 21: one call of each arm per model, on tic-tac-toe (the dearer world). 4 calls."""
    return _spec("p21", [("keep_general", "keep_general", None, 0, 1), ("both_general", None, None, 0, 1)],
                 worlds=("tictactoe",))


def _claims_block(texts):
    return "\n".join(f"- `{t}`" for t in texts)


def prior_prompt(c, w, target, op, plain, rounds=None):
    """Prompts for the arrangements that show earlier plain answers (batch 1 and batch 10 plain calls; batch 7b
    for the rule worlds). Round 2 of the population loop also draws on the round 1 answers in `rounds`."""
    cell = plain[(c["world"], c["model"])]
    if c["condition"] == "population_r2":
        cell = dict(cell, **{r["id"]: r for r in rounds[(c["world"], c["model"])]})
    if c["condition"] == "population_ho":   # batch 14: batch 1 plain answers only
        cell = {k: r for k, r in cell.items() if r["id"].startswith("b1-")}
    if c["condition"].startswith("population") or c["condition"] == "both_general":
        # the three right plain claims that are best (equal to the plain envelope) on the most objects
        vecs = []
        for r in cell.values():
            for t in extract_claims(r["reply"]["result"], K):
                j, v = judge(t, w, target, op)
                if j["status"] == "true":
                    vecs.append((j["text"], v))
        env = [min(col) if op == "<=" else max(col) for col in zip(*[v for _, v in vecs])]
        seen, picked = set(), []
        for text, v in sorted(vecs, key=lambda tv: -sum(abs(a - b) < 1e-9 for a, b in zip(tv[1], env))):
            key = tuple(round(x, 6) for x in v)
            if key not in seen:
                seen.add(key)
                picked.append(text)
            if len(picked) == 3:
                break
        text = POP_INTRO + "\n" + _claims_block(picked) + "\n" + POP_OUTRO
        if c["condition"] == "population_wide":   # batch 15
            text = POP_INTRO + "\n" + _claims_block(picked) + "\n" + POP_WIDE
        if c["condition"] == "population_ls":     # batch 15: licensed long shot, no keep going
            text = text.rsplit(" They must", 1)[0] + " " + MECHANISMS["long_shot"]
        if c["condition"] == "population_keep":   # batch 12: the keep going plus long shot text replaces the last sentence
            text = text.rsplit(" They must", 1)[0] + " " + MECHANISMS["keep_long_shot"]
        if c["condition"] == "both_general":      # batch 21: the skill's level 4 text, the picked claims as attempts
            text = BOTH_GENERAL.format(d1=f"`{picked[0]}`", d2=f"`{picked[1]}`", d3=f"`{picked[2]}`")
        ids = sorted(r["id"] for r in cell.values())
    elif c["condition"] == "show_forbid":
        prior = cell[c["sample"]]
        text = FORBID_INTRO + "\n" + _claims_block(extract_claims(prior["reply"]["result"], K)) + "\n" + FORBID_OUTRO
        ids = [prior["id"]]
    else:
        a, b = cell[c["sample"]], cell[c["sample"] + 12]
        text = (DISAGREE_INTRO + "\nFirst attempt:\n" + _claims_block(extract_claims(a["reply"]["result"], K))
                + "\nSecond attempt:\n" + _claims_block(extract_claims(b["reply"]["result"], K)) + "\n" + DISAGREE_OUTRO)
        ids = [a["id"], b["id"]]
    return build_prompt(w, target, op, K, None, text=text), ids


RULE_WORLDS = ("integers_rule", "tictactoe_rule")


def spec_pilot7():
    """Transfer task pilot: plain and keep going with long shot, Opus, one per rule world = 4 calls."""
    return _spec("p7", [("plain", "plain", None, 0, 1), ("keep_long_shot", "keep_long_shot", None, 0, 1)],
                 worlds=RULE_WORLDS, models=("opus",))


def spec_batch7b():
    """Transfer test (decision 8): plain baseline and keep going with long shot on the rule worlds.
    18 per cell = 72 calls (The user chose this over 96 with keep going alone, after pilot 7's costs)."""
    return _spec("b7b", [("plain", "plain", None, 0, 12), ("keep_long_shot", "keep_long_shot", None, 0, 6)],
                 worlds=RULE_WORLDS)


def spec_twin():
    """Confirming batch for weakest_case (decision 5), held for later."""
    return _spec("tw", [("plain", "plain", None, 12, 6), ("weakest_case", "weakest_case", None, 6, 6),
                        ("strongest_case", "strongest_case", None, 0, 6),
                        ("plain_xhigh", "plain", "xhigh", 0, 6)])


def spec_pilot():
    """Plain prompt at three effort levels, one call per cell and level = 12 calls."""
    return _spec("pi", [(f"plain_{e}", "plain", e, 0, 1) for e in ("low", "medium", "high")])


SPECS = {"pilot": spec_pilot, "smoke": spec_smoke, "batch1": spec_batch1, "batch2": spec_batch2, "batch3": spec_batch3,
         "batch4": spec_batch4, "batch5": spec_batch5, "batch6": spec_batch6, "pilot6": spec_pilot6,
         "batch7a": spec_batch7a, "pilot7": spec_pilot7, "batch7b": spec_batch7b, "batch8": spec_batch8, "batch9": spec_batch9, "batch10": spec_batch10, "pilot11": spec_pilot11, "batch11": spec_batch11, "batch12": spec_batch12, "batch13": spec_batch13, "pilot13": spec_pilot13, "batch14": spec_batch14, "pilot15": spec_pilot15, "batch15": spec_batch15, "batch17": spec_batch17, "pilot16": spec_pilot16, "batch16a": spec_batch16a, "pilot20b": spec_pilot20b, "batch20b": spec_batch20b, "batch16b": spec_batch16b, "pilot21": spec_pilot21, "batch21": spec_batch21, "batch22": spec_batch22,
         "twin": spec_twin}


CALL_BUDGET = None   # --max-call-cost: passed to `claude -p --max-budget-usd` (added 8 December 2026, untested)


def call_claude(model, prompt, effort=None, timeout=1800):
    env = {k: v for k, v in os.environ.items() if k != "ANTHROPIC_API_KEY"}
    cwd = os.path.join(RESULTS, "_cwd")   # an empty folder, so no project files are in reach
    os.makedirs(cwd, exist_ok=True)
    cmd = ["claude", "-p", prompt, "--model", model, "--system-prompt", SYSTEM, "--tools", "",
           "--strict-mcp-config", "--no-session-persistence", "--output-format", "json"]
    if effort:
        cmd += ["--effort", effort]
    if CALL_BUDGET:
        cmd += ["--max-budget-usd", str(CALL_BUDGET)]
    t0 = time.time()
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=cwd, timeout=timeout)
        reply = json.loads(proc.stdout)
        reply["returncode"] = proc.returncode
    except subprocess.TimeoutExpired:
        reply = dict(is_error=True, result=None, stderr=f"timed out after {timeout}s")
    except json.JSONDecodeError:
        reply = dict(is_error=True, result=None, stdout=proc.stdout[-2000:], stderr=proc.stderr[-2000:])
    reply["wall_seconds"] = round(time.time() - t0, 1)
    return reply


def loop_report(world, target, op, texts):
    """The checker's report on earlier answers: right or wrong, and where each is furthest off.

    It reports only on the model's own answers. It says nothing about other answers or the pool.
    """
    if getattr(world, "construct", None):   # decision 10: the construction's own checker report
        from construct import SPECS as CSPECS
        return "\n".join([LOOP_INTRO] + [CSPECS[world.construct]["report"](t) for t in texts] + [LOOP_OUTRO])
    tvals = target_values(world, target)
    lines = [LOOP_INTRO]
    for t in texts:
        j, vals = judge(t, world, target, op)
        if j["status"] == "unparsable":
            lines.append(f"- `{t}`: could not be read ({j['reason']}).")
        elif j["status"] == "undefined":
            lines.append(f"- `{j['text']}`: has no value at {j['counterexample']} ({j['reason']}).")
        elif j["status"] == "false":
            lines.append(f"- `{j['text']}`: fails, for example at {j['counterexample']}, where the actual value "
                         f"is {j['counter_target']:g} and yours gives {j['counter_bound']:.6g}.")
        else:
            i = max(range(len(vals)), key=lambda i: abs(vals[i] - tvals[i]))
            lines.append(f"- `{j['text']}`: holds everywhere. It equals the actual value on "
                         f"{j['touch_share']:.0%} of the objects. It is furthest off at "
                         f"{world.objects[i]['label']}, where the actual value is {tvals[i]:g} "
                         f"and yours gives {vals[i]:.6g}.")
    lines.append(LOOP_OUTRO)
    return "\n".join(lines)


def n_model_calls(c):
    return 2 if c["condition"] in TWO_CALLS else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("batch", choices=sorted(SPECS))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--max-call-cost", type=float, default=None,
                    help="per-call cap in dollars, passed to claude -p --max-budget-usd (untested: no call has hit it yet)")
    ap.add_argument("--only", default=None, help="run only calls whose id contains this text")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--max-cost", type=float, default=None,
                    help="start a call only if spent plus running calls (each at the dearest call of its model, at least $1 Opus / $0.25 Sonnet) stays under this, at API prices")
    args = ap.parse_args()

    global CALL_BUDGET
    CALL_BUDGET = args.max_call_cost
    if os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY is set. This project only uses the subscription. Unset it and rerun.")

    calls = SPECS[args.batch]()
    out_path = os.path.join(RESULTS, f"{args.batch}.jsonl")
    done = set()
    if os.path.exists(out_path):
        for line in open(out_path):
            rec = json.loads(line)
            if not rec["reply"].get("is_error"):
                done.add(rec["id"])
    todo = [c for c in calls if c["id"] not in done]
    if args.only:
        todo = [c for c in todo if args.only in c["id"]]
    worlds = {name: WORLDS[name]() for name in {c["world"] for c in calls}}

    first_round = {}   # the checker loop starts from batch 1's plain replies
    if any(c["condition"] in ("checker_loop", "checker_keep") for c in calls):
        for b in ("batch1", "batch16a"):
            if not os.path.exists(os.path.join(RESULTS, f"{b}.jsonl")):
                continue
            for line in open(os.path.join(RESULTS, f"{b}.jsonl")):
                r = json.loads(line)
                if r["condition"] == "plain" and not r["reply"].get("is_error"):
                    first_round[(r["world"], r["model"], r["sample"])] = r

    plain_pool = {}   # (world, model) -> sample -> record, from batch 1 and batch 10 plain calls
    if any(c["condition"] in PRIOR_ARMS for c in calls):
        for b in ("batch1", "batch10", "batch7b", "pilot16", "batch16a"):
            if not os.path.exists(os.path.join(RESULTS, f"{b}.jsonl")):
                continue
            for line in open(os.path.join(RESULTS, f"{b}.jsonl")):
                r = json.loads(line)
                if r["condition"] == "plain" and not r["reply"].get("is_error"):
                    plain_pool.setdefault((r["world"], r["model"]), {})[r["sample"]] = r
    rounds = {}   # (world, model) -> population answers of batches 11 and 12, for round 2
    if any(c["condition"] == "population_r2" for c in calls):
        for b in ("batch11", "batch12"):
            for line in open(os.path.join(RESULTS, f"{b}.jsonl")):
                r = json.loads(line)
                if r["condition"] in ("population", "population_keep") and not r["reply"].get("is_error"):
                    rounds.setdefault((r["world"], r["model"]), []).append(r)

    for c in calls:
        target, op = TASKS[c["world"]]
        w = worlds[c["world"]]
        c.update(target=target, op=op, k=K)
        if c["condition"] == "blind_relay":
            c["angle_prompt"] = build_angle_prompt(w, target, op, K)   # the second prompt needs the angle
        elif c["condition"] in PRIOR_ARMS:
            c["prompt"], c["prior_ids"] = prior_prompt(c, w, target, op, plain_pool, rounds)
        elif c["condition"] in ("checker_loop", "checker_keep"):
            prior = first_round[(c["world"], c["model"], c["sample"])]
            report = loop_report(w, target, op, extract_claims(prior["reply"]["result"], K))
            if c["condition"] == "checker_keep":
                report += " " + LOOP_KEEP
            c.update(prior_id=prior["id"], prompt=build_prompt(w, target, op, K, None, text=report))
        else:
            c["prompt"] = build_prompt(w, target, op, K, c["mechanism"])

    n_todo = sum(n_model_calls(c) for c in todo)
    print(f"{args.batch}: {sum(n_model_calls(c) for c in calls)} model calls in the spec, "
          f"{len(done)} answers already done, {n_todo} model calls to run")
    if args.dry_run:
        counts = {}
        for c in calls:
            key = (c["world"], c["model"], c["condition"], c["effort"] or "")
            counts[key] = counts.get(key, 0) + n_model_calls(c)
        for key, n in sorted(counts.items()):
            print(f"  {n:3d}  {key[0]:10s} {key[1]:7s} {key[2]} {key[3]}")
        shown = set()
        for c in calls:
            if c["world"] == "integers" and c["condition"] not in shown:
                shown.add(c["condition"])
                print(f"\n--- prompt for {c['condition']} ---\n" + c.get("prompt", c.get("angle_prompt")))
        return

    os.makedirs(RESULTS, exist_ok=True)

    # Cost guard. A call starts only if what is spent, plus every running call and this one priced at the
    # dearest call of its model so far but never below FLOOR, stays under the cap. Batch 12 overran its cap
    # by $2.34 (no guard on running calls) and batch 13 by $1.84 (cheap calls set the price, then four Opus
    # calls of up to $1.89 started together). Calls not started are picked up by running the batch again.
    FLOOR = {"opus": 1.0, "sonnet": 0.25}
    spent, flying, dearest = [0.0], [], {}
    lock = threading.Lock()

    def price(m):
        return max(dearest.get(m, 0.0), FLOOR.get(m, 1.0))

    def run(c):
        with lock:
            if args.max_cost is not None and spent[0] + sum(price(m) for m in flying + [c["model"]]) >= args.max_cost:
                return dict(c, reply=dict(is_error=True, result=None, stderr="not started: cost cap reached"),
                            stages=[], system=SYSTEM)
            flying.append(c["model"])
        try:
            rec = run_one(c)
        finally:
            with lock:
                flying.remove(c["model"])
        cost = (rec["reply"].get("total_cost_usd") or 0) + sum(s.get("total_cost_usd") or 0 for s in rec["stages"])
        with lock:
            spent[0] += cost
            dearest[c["model"]] = max(dearest.get(c["model"], 0.0), cost)
        return rec

    def run_one(c):
        if c["condition"] == "blind_relay":
            first = call_claude(c["model"], c["angle_prompt"], c["effort"])
            if first.get("is_error") or not first.get("result"):
                return dict(c, reply=dict(first, is_error=True), stages=[], system=SYSTEM)
            angle = first["result"].strip()[:1500]
            w = worlds[c["world"]]
            prompt = build_prompt(w, c["target"], c["op"], K, None, text=RELAY_USE.format(angle=angle))
            return dict(c, prompt=prompt, angle=angle, stages=[first], system=SYSTEM,
                        reply=call_claude(c["model"], prompt, c["effort"]))
        return dict(c, reply=call_claude(c["model"], c["prompt"], c["effort"]), stages=[], system=SYSTEM)

    with ThreadPoolExecutor(max_workers=args.workers) as pool, open(out_path, "a") as out:
        for i, rec in enumerate(pool.map(run, todo), 1):
            out.write(json.dumps(rec) + "\n")
            out.flush()
            r = rec["reply"]
            status = "ERROR" if r.get("is_error") else "ok"
            cost = (r.get("total_cost_usd") or 0) + sum(s.get("total_cost_usd") or 0 for s in rec["stages"])
            print(f"  [{i}/{len(todo)}] {rec['id']} {status} {r.get('wall_seconds')}s cost={cost:.4f}", flush=True)


if __name__ == "__main__":
    main()
