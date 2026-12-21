"""The skill in use: `claude -p` with the creativity-booster skill loaded, subagents allowed and no shell.

The skill was called creativity-engine until 9 December 2026. Records made before the rename keep that name
in the prompt they sent and in their skill calls, and `triggered` reads both.

Every other batch attaches a tested text to a prompt with tools off. Here the model gets the user's request,
is told to use the skill at a level, and does the rest itself: it reads the skill, reads its texts file, and
for level 3 starts its own draft subagents. The tools are Skill, Read and the subagent tool only, so the
model cannot run a program to search for answers. The no-skill arms run under the same setup with skills
disabled, so the two differ only in the skill.

Never uses an API key: the run stops if ANTHROPIC_API_KEY is set. Never uses --bare.

  python3 -B lab/skilluse.py pilot --dry-run
  python3 -B lab/skilluse.py pilot --max-cost 6
  python3 -B lab/skilluse.py score pilot

The batch itself (skilluse-plan.md) has three parts, bound, open and trigger, and a six-call cost check, check:

  python3 -B lab/skilluse.py check --max-cost 4
  python3 -B lab/skilluse.py bound --max-cost 11
  python3 -B lab/skilluse.py summary

The frozen-skill batch (skillfrozen-plan.md): fzcheck, fzscored, fzunnamed, fztrig-sonnet, fztrig-opus, and

  python3 -B lab/skilluse.py fzsummary

The retest on the third frozen text (the "Third freeze" section of skillfrozen-plan.md): fz3unnamed, fz3scored,
then fz3nocap (eight Sonnet calls at level 3 with no cost cap on the call), and

  python3 -B lab/skilluse.py fz3summary

The retest on the fourth frozen text (the "Fourth freeze" section): fz4-sonnet and fz4-opus, side by side, and

  python3 -B lab/skilluse.py fz4summary
"""
import argparse
import json
import re
import os
import subprocess
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import openlist as O  # noqa: E402
from claims import extract_claims  # noqa: E402
from prompts import build_prompt  # noqa: E402
from run import K, RESULTS, TASKS  # noqa: E402

TOOLS = "Skill,Read,Agent"
SKILL = "creativity-booster"
OLD_SKILL = "creativity-engine"   # its name until 9 December 2026
ASK = "Use the " + SKILL + " skill, level {level}."
OUT = os.path.join(RESULTS, "skilluse")


def task_prompt(c):
    if c["kind"] == "open":
        return O.base_prompt(c["task"])
    from worlds import WORLDS
    target, op = TASKS[c["task"]]
    return build_prompt(WORLDS[c["task"]](), target, op, K, "plain")


def user_prompt(c):
    if c["kind"] == "trigger":
        return c["text"]   # the request alone: nothing names the skill
    p = task_prompt(c)
    if c["arm"] == "unnamed":   # asks for originality, names neither the skill nor a level
        return p + "\n\n" + (WANT_OPEN if c["kind"] == "open" else WANT_SCORED)
    if c["arm"] == "skill":
        return p + "\n\n" + ASK.format(level=c["level"])
    if c["arm"] == "one_line":
        return p + "\n\n" + O.UNUSUAL
    return p  # no_skill


def spec_pilot():
    """One open request at level 2 and one scored task at level 3, per model: 4 calls, cheapest first."""
    calls = []
    for model, caps in (("sonnet", (0.6, 1.0)), ("opus", (1.2, 3.0))):
        calls.append(dict(id=f"su-pilot-{model}-open-uses-l2", model=model, kind="open", task="uses",
                          arm="skill", level=2, cap=caps[0]))
        calls.append(dict(id=f"su-pilot-{model}-bound-integers-l3", model=model, kind="bound", task="integers",
                          arm="skill", level=3, cap=caps[1]))
    return calls


# The frozen-skill batch (skillfrozen-plan.md). FROZEN is the fourth frozen text (17 December 2026), the one the fz4
# parts run on. The batch's 230 calls were made on FROZEN_SECOND and the first retest's (the fz3 parts) on
# FROZEN_THIRD; FROZEN_SHIPPED is the text shipped on 10 December (the third with its statements of results brought
# up to date), which was never run. Each record carries the hash of its text.
FROZEN = {"SKILL.md": "97ae602f2a876d5c0428c8e1cd632c75a1fb93607886c0f70b213c71e5e6b0f9",
          "references/texts.md": "bdc28ec6d8c38a350befea159f7215b523e58bbeb19992e5db72239dd2c50a32"}
FROZEN_SHIPPED = "44b4bf3f81d2f8254776b8f9fa782cb8c7a36073f81084116cb4e9bb5d9b285c"
FROZEN_SECOND = "7f11f9ee5d596b6f36f9aa8859ff76eba89e811e6d0687771b3d4b01978ba8c0"
FROZEN_THIRD = "13265becaa92a56c462ff76c5405c72579782bf1cde2cf7876a688edd2f19773"
INSTALLED = os.path.expanduser("~/.claude/skills/" + SKILL)
WANT_SCORED = "The standard bounds are not what I am after. Give me more original ones that beat them."
WANT_OPEN = "The usual answers to this are too predictable. Give me more original ones."
FZ_WORLDS = ("graphs", "permutations")   # the confirming batch's two tasks; the skill was never run on them
FZ_ARMS = (  # label, arm, level, effort, cap for Sonnet, cap for Opus
    ("no_skill", "no_skill", None, None, 0.4, 0.8),
    ("l2", "skill", 2, None, 0.6, 1.5),
    ("l3", "skill", 3, None, 1.0, 5.0),   # Opus cap raised from 3.0 after the second check (level 4 cost $3.10)
    ("l4", "skill", 4, None, 2.0, 5.0),
    ("xhigh", "no_skill", None, "xhigh", 2.0, 5.0),   # was "max" in the first freeze: it gave no reply at these caps
)
FZ_N, FZ_UNNAMED_N, FZ_TRIG_REPEATS = 4, 3, 2
FZ_CHECK = ("su-fzscored-sonnet-graphs-l4-0", "su-fzscored-opus-graphs-l2-0", "su-fzscored-opus-graphs-l4-0",
            "su-fzunnamed-opus-graphs-0", "su-fzscored-sonnet-graphs-xhigh-0", "su-fzscored-opus-graphs-xhigh-0")
FZ_EARLIER = ("fz1scored", "fz1unnamed")   # the five calls made on the first frozen text; reported apart


def frozen_ok():
    """True when the installed skill is byte for byte the frozen one."""
    import hashlib
    try:
        return all(hashlib.sha256(open(os.path.join(INSTALLED, f), "rb").read()).hexdigest() == h
                   for f, h in FROZEN.items())
    except OSError:
        return False


def spec_fzscored():
    """Two bound tasks: no skill, no skill at xhigh effort, and the skill asked for at levels 2, 3 and 4."""
    calls = []
    for mi, model in enumerate(("sonnet", "opus")):
        for world in FZ_WORLDS:
            for label, arm, level, effort, *caps in FZ_ARMS:
                for s in range(FZ_N):
                    calls.append(dict(id=f"su-fzscored-{model}-{world}-{label}-{s}", model=model, kind="bound",
                                      task=world, arm=arm, level=level, effort=effort, label=label, cap=caps[mi]))
    return sorted(calls, key=lambda c: c["cap"])


def spec_fzunnamed():
    """The request plus one sentence asking for originality; the skill and the level are not named."""
    calls = []
    for model, scored_cap, open_cap in (("sonnet", 2.0, 0.6), ("opus", 5.0, 1.2)):
        for task in OPEN_REQS:
            calls += [dict(id=f"su-fzunnamed-{model}-{task}-{s}", model=model, kind="open", task=task, arm="unnamed",
                           level=None, cap=open_cap) for s in range(FZ_UNNAMED_N)]
        for task in FZ_WORLDS:
            calls += [dict(id=f"su-fzunnamed-{model}-{task}-{s}", model=model, kind="bound", task=task,
                           arm="unnamed", level=None, cap=scored_cap) for s in range(FZ_UNNAMED_N)]
    return sorted(calls, key=lambda c: c["cap"])


def spec_fztrig(models=("sonnet", "opus")):
    """Thirty prompts from an outside writer, each sent alone, twice per model."""
    from triggers2 import TRIGGERS2
    return [dict(id=f"su-fztrig-{model}-{t['id']}-{k}", model=model, kind="trigger", task=t["id"], arm="trigger",
                 level=None, cap=cap, text=t["text"], group=t["group"])
            for model, cap in (("sonnet", 0.8), ("opus", 2.0)) if model in models
            for k in range(FZ_TRIG_REPEATS) for t in TRIGGERS2]


FZ3_ARMS = (("sonnet", "l3", 3, 1.0), ("sonnet", "l4", 4, 2.0), ("opus", "l4", 4, 5.0))   # model, label, level, cap


def spec_fz3scored():
    """The retest on the third frozen text: the skill asked for at levels 3 and 4 on Sonnet and level 4 on Opus."""
    return sorted([dict(id=f"su-fz3scored-{model}-{world}-{label}-{s}", model=model, kind="bound", task=world,
                        arm="skill", level=level, effort=None, label=label, cap=cap)
                   for model, label, level, cap in FZ3_ARMS for world in FZ_WORLDS for s in range(FZ_N)],
                  key=lambda c: c["cap"])


def spec_fz3unnamed():
    """The level-not-named part again, on the third frozen text: same requests, sizes and caps."""
    return [dict(c, id=c["id"].replace("su-fzunnamed-", "su-fz3unnamed-")) for c in spec_fzunnamed()]


def spec_fz3nocap():
    """Sonnet at level 3 again on the third text, with no cost cap on the call (cap None: the flag is left out).
    Asks one thing: whether the cap is what makes Sonnet skip its drafts. The runner's total is the only stop."""
    return [dict(id=f"su-fz3nocap-sonnet-{world}-l3-{s}", model="sonnet", kind="bound", task=world, arm="skill",
                 level=3, effort=None, label="l3", cap=None) for world in FZ_WORLDS for s in range(FZ_N)]


FZ4_ARMS = (("sonnet", "l3", 3, None), ("opus", "l3", 3, 5.0), ("opus", "l4", 4, 5.0))   # model, label, level, cap


def spec_fz4unnamed(models=("sonnet", "opus")):
    """The level-not-named part on the fourth frozen text: same requests and sizes. Sonnet has no cost cap on the
    call (the cap may be what made Sonnet skip its drafts); Opus keeps its caps. Open requests first."""
    calls = []
    for model, scored_cap, open_cap in (("sonnet", None, None), ("opus", 5.0, 1.2)):
        if model not in models:
            continue
        for task in OPEN_REQS:
            calls += [dict(id=f"su-fz4unnamed-{model}-{task}-{s}", model=model, kind="open", task=task,
                           arm="unnamed", level=None, cap=open_cap) for s in range(FZ_UNNAMED_N)]
        for task in FZ_WORLDS:
            calls += [dict(id=f"su-fz4unnamed-{model}-{task}-{s}", model=model, kind="bound", task=task,
                           arm="unnamed", level=None, cap=scored_cap) for s in range(FZ_UNNAMED_N)]
    return calls


def spec_fz4scored(models=("sonnet", "opus")):
    """The skill asked for by level on the fourth frozen text: level 3 on Sonnet, levels 3 and 4 on Opus."""
    return [dict(id=f"su-fz4scored-{model}-{world}-{label}-{s}", model=model, kind="bound", task=world,
                 arm="skill", level=level, effort=None, label=label, cap=cap)
            for model, label, level, cap in FZ4_ARMS if model in models for world in FZ_WORLDS for s in range(FZ_N)]


def spec_fz4(model):
    """One model's calls in the plan's order: level not named, then level 3, then (Opus) level 4."""
    return spec_fz4unnamed((model,)) + spec_fz4scored((model,))


def spec_fzcheck():
    """Six calls of kinds not yet priced; they are the first calls of their cells, not extra ones."""
    every = {c["id"]: c for c in spec_fzscored() + spec_fzunnamed()}
    return [every[i] for i in FZ_CHECK]


REPEATS_BOUND, REPEATS_OPEN = 6, 3
OPEN_REQS = ("names", "uses", "gifts")
PARTS = ("bound", "open", "trigger")
CHECK = ("su-bound-sonnet-no_skill-0", "su-bound-opus-no_skill-0", "su-trigger-sonnet-t01", "su-trigger-sonnet-n01",
         "su-trigger-opus-t01", "su-trigger-opus-n01")


def spec_bound():
    """Integers, the divisor bound: no skill against the skill asked for at level 3. Sonnet first, dearest last."""
    calls = []
    for model, plain_cap, skill_cap in (("sonnet", 0.4, 1.0), ("opus", 0.8, 3.0)):
        for arm, level, cap in (("no_skill", None, plain_cap), ("skill", 3, skill_cap)):
            for s in range(REPEATS_BOUND):
                calls.append(dict(id=f"su-bound-{model}-{arm}-{s}", model=model, kind="bound", task="integers",
                                  arm=arm, level=level, cap=cap))
    return sorted(calls, key=lambda c: c["cap"])


def spec_bound2():
    """Sonnet's six level 3 calls again, after the level 3 step was reworded (skilluse-plan.md, last section)."""
    return [dict(id=f"su-bound2-sonnet-skill-{s}", model="sonnet", kind="bound", task="integers", arm="skill",
                 level=3, cap=1.0) for s in range(REPEATS_BOUND)]


def spec_open():
    """Three open requests: no skill, the one line with no skill, and the skill asked for at level 2."""
    calls = []
    for model, plain_cap, skill_cap in (("sonnet", 0.4, 0.6), ("opus", 0.8, 1.2)):
        for req in OPEN_REQS:
            for arm, level, cap in (("no_skill", None, plain_cap), ("one_line", None, plain_cap),
                                    ("skill", 2, skill_cap)):
                for s in range(REPEATS_OPEN):
                    calls.append(dict(id=f"su-open-{model}-{req}-{arm}-{s}", model=model, kind="open", task=req,
                                      arm=arm, level=level, cap=cap))
    return calls


def spec_trigger():
    """Each trigger prompt once per model, sent alone with the skill installed."""
    from triggers import TRIGGERS
    return [dict(id=f"su-trigger-{model}-{t['id']}", model=model, kind="trigger", task=t["id"], arm="trigger",
                 level=None, cap=cap, text=t["text"], should=t["should"])
            for model, cap in (("sonnet", 0.8), ("opus", 2.0)) for t in TRIGGERS]


def spec_check():
    """The first six calls of the batch, one of each kind not yet priced. Their records go to the parts' files."""
    every = {c["id"]: c for part in PARTS for c in SPECS[part]()}
    return [every[i] for i in CHECK]


SPECS = {"pilot": spec_pilot, "bound": spec_bound, "bound2": spec_bound2, "open": spec_open, "trigger": spec_trigger,
         "check": spec_check, "fzcheck": spec_fzcheck, "fzscored": spec_fzscored, "fzunnamed": spec_fzunnamed,
         "fztrig-sonnet": lambda: spec_fztrig(("sonnet",)), "fztrig-opus": lambda: spec_fztrig(("opus",)),
         "fz3scored": spec_fz3scored, "fz3unnamed": spec_fz3unnamed, "fz3nocap": spec_fz3nocap,
         "fz4-sonnet": lambda: spec_fz4("sonnet"), "fz4-opus": lambda: spec_fz4("opus"),
         # the scored part, one model at a time, so that the two can run side by side
         "fzscored-sonnet": lambda: [c for c in spec_fzscored() if c["model"] == "sonnet"],
         "fzscored-opus": lambda: [c for c in spec_fzscored() if c["model"] == "opus"]}


def call(c, timeout=2400):
    env = {k: v for k, v in os.environ.items() if k != "ANTHROPIC_API_KEY"}
    cwd = os.path.join(RESULTS, "_skillcwd")   # an empty folder, so no project files are in reach by default
    os.makedirs(cwd, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    cmd = ["claude", "-p", user_prompt(c), "--model", c["model"], "--tools", TOOLS, "--allowed-tools", TOOLS,
           "--strict-mcp-config", "--no-session-persistence", "--output-format", "stream-json", "--verbose",
           "--forward-subagent-text"]
    if c["cap"] is not None:
        cmd += ["--max-budget-usd", str(c["cap"])]
    if c["arm"] not in ("skill", "trigger", "unnamed"):
        cmd.append("--disable-slash-commands")
    if c.get("effort"):
        cmd += ["--effort", c["effort"]]
    t0 = time.time()
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=cwd, timeout=timeout)
        stdout, stderr, code = proc.stdout, proc.stderr, proc.returncode
    except subprocess.TimeoutExpired as ex:
        stdout = ex.stdout.decode() if isinstance(ex.stdout, bytes) else (ex.stdout or "")
        stderr, code = f"timed out after {timeout}s", None
    path = os.path.join(OUT, c["id"] + ".stream.jsonl")
    if os.path.exists(path):   # a call run again: keep the earlier attempt's stream beside the new one
        n = 1
        while os.path.exists(os.path.join(OUT, f"{c['id']}.attempt{n}.stream.jsonl")):
            n += 1
        os.replace(path, os.path.join(OUT, f"{c['id']}.attempt{n}.stream.jsonl"))
    with open(path, "w") as f:
        f.write(stdout)
    rec = dict(c, prompt=user_prompt(c), wall_seconds=round(time.time() - t0, 1), returncode=code,
               stderr=stderr[-2000:], **digest(stdout))
    return rec


def digest(stdout):
    """What the stream shows: the setup, every tool call (the parent's and the subagents'), and the result."""
    init, result, tools = None, None, []
    for line in stdout.splitlines():
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        if ev.get("type") == "system" and ev.get("subtype") == "init":
            skills = ev.get("skills") or []
            init = dict(model=ev.get("model"), tools=ev.get("tools"), mcp_servers=ev.get("mcp_servers"),
                        permissionMode=ev.get("permissionMode"), claude_code_version=ev.get("claude_code_version"),
                        skills_loaded=len(skills), has_skill=SKILL in skills)
        elif ev.get("type") == "assistant":
            for block in (ev.get("message") or {}).get("content") or []:
                if block.get("type") == "tool_use":
                    tools.append(dict(name=block.get("name"), input=block.get("input"),
                                      sub=bool(ev.get("parent_tool_use_id"))))
        elif ev.get("type") == "result":
            result = ev
    return clean(dict(init=init, tool_calls=tools, reply=result))


def clean(obj):
    """No personal paths in the saved record. The raw stream, which also lists every skill installed on the
    machine, stays in results/skilluse/ and is not packaged."""
    home = os.path.expanduser("~")
    text = json.dumps(obj).replace(home, "~").replace(home.replace("/", "-"), "-HOME")
    text = re.sub(r"-HOME-[A-Za-z0-9-]+", "-HOME-PROJECT", text)   # the project folder's name, in temp paths
    text = re.sub(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", "SESSION", text)
    return json.loads(text)


def load(batch):
    path = os.path.join(RESULTS, batch_file(batch))
    if not os.path.exists(path):
        return {}
    return {r["id"]: r for r in map(json.loads, open(path))}


def attempts(batch):
    """Every record in a part's file, by id: a call run again after no reply has two."""
    path = os.path.join(RESULTS, batch_file(batch))
    out = {}
    if os.path.exists(path):
        for r in map(json.loads, open(path)):
            out.setdefault(r["id"], []).append(r)
    return out


def batch_file(batch):
    return f"skilluse-{batch}.jsonl"


def part_of(c):
    """Which file a call's record goes to: the check's six calls are filed with the part they belong to."""
    return "pilot" if c["id"].startswith("su-pilot-") else c["id"].split("-")[1]


def usable(r):
    rep = r.get("reply") or {}
    if r.get("kind") == "trigger":
        # whether the skill was called is read from the stream, so a call that hit its cost cap still counts
        return bool(r.get("init")) and bool(rep)
    return isinstance(rep.get("result"), str) and not rep.get("is_error")


def triggered(r):
    """The main session called the Skill tool with this skill (a subagent's call does not count)."""
    return any(t["name"] == "Skill" and not t["sub"]
               and any(name in str((t.get("input") or {}).get("skill")) for name in (SKILL, OLD_SKILL))
               for t in r.get("tool_calls") or [])


def run(batch, max_cost, dry):
    calls = SPECS[batch]()
    done = {}
    for part in sorted({part_of(c) for c in calls}):
        done.update(load(part))
    ids = {c["id"] for c in calls}
    spent = sum(((r.get("reply") or {}).get("total_cost_usd") or 0) for i, r in done.items() if i in ids)
    tried = {}
    for part in sorted({part_of(c) for c in calls}):
        tried.update({i: len(v) for i, v in attempts(part).items()})
    spent = sum(((r.get("reply") or {}).get("total_cost_usd") or 0)   # every attempt's cost counts
                for part in sorted({part_of(c) for c in calls}) for i, v in attempts(part).items() if i in ids for r in v)
    # a call with no usable reply is run again once; after a second failure it stays in the record as failed
    todo = [c for c in calls if not (c["id"] in done and usable(done[c["id"]])) and tried.get(c["id"], 0) < 2]
    print(f"{batch}: {len(calls)} calls, {len(calls) - len(todo)} done, spent ${spent:.2f}")
    if dry:
        for c in todo:
            print(c["id"], "cap", c["cap"])
        print("--- first prompt ---\n" + user_prompt(todo[0]) if todo else "")
        return
    if os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY is set; stopping.")
    if batch.startswith("fz") and not batch.startswith("fz4"):
        sys.exit("the fz and fz3 parts were made on the second and third frozen texts and are complete; only the "
                 "fz4 parts run on the text now frozen (skillfrozen-plan.md).")
    if batch.startswith("fz4") and not frozen_ok():
        sys.exit("the installed skill is not the fourth frozen text; stopping.")
    for c in todo:
        if spent + (c["cap"] or 1.0) > max_cost:   # a call with no cap is counted as $1 here
            print(f"not started: {c['id']} (spent ${spent:.2f} + cap ${c['cap']} would pass ${max_cost})")
            continue
        rec = call(c)
        if batch.startswith("fz"):
            rec["skill_sha256"] = FROZEN["SKILL.md"]
        with open(os.path.join(RESULTS, batch_file(part_of(c))), "a") as f:
            import fcntl
            fcntl.flock(f, fcntl.LOCK_EX)   # two runners may write to one file
            f.write(json.dumps(rec) + "\n")
        rep = rec.get("reply") or {}
        cost = rep.get("total_cost_usd") or 0
        spent += cost
        names = [("sub:" if t["sub"] else "") + t["name"] for t in rec["tool_calls"]]
        print(f"{c['id']}: ${cost:.3f}, {rec['wall_seconds']}s, turns {rep.get('num_turns')}, "
              f"error {rep.get('is_error')}, tools {names}")
        if not usable(rec):
            why = (rep.get("subtype") or rec["stderr"])[:300]
            if rep.get("subtype") != "error_max_budget_usd":
                print("  stopping: the call gave no usable reply;", why)
                break
            print("  no usable reply (cost cap);", "second failure, left as failed" if tried.get(c["id"], 0) else
                  "it is run again once when the runner is next started")
    print(f"spent ${spent:.2f}")


def out_tokens(rep):
    return sum((m.get("outputTokens") or 0) for m in (rep.get("modelUsage") or {}).values())


def score(batch):
    """Program checks only: fit to the stated limits and overlap with plain replies; claims true and original."""
    import math
    from score import envelope, judge, tighter_at
    from worlds import WORLDS
    recs = [r for r in load(batch).values()]
    plain_open = {}
    for b in ("pilot18", "batch18", "pilot19", "batch19", "batch21a"):
        for r in O.load(b).values():
            if r["arm"] in ("plain", "draft") and (r["reply"].get("result")):
                plain_open.setdefault((r["req"], r["model"]), []).append([O.tokens(i) for i in O.reply_items(r)])
    for r in recs:
        rep = r.get("reply") or {}
        used = [("sub:" if t["sub"] else "") + t["name"] for t in r["tool_calls"]]
        head = (f"{r['id']}: ${rep.get('total_cost_usd') or 0:.3f}, {r['wall_seconds']}s, "
                f"{out_tokens(rep)} output tokens, tools {used}")
        if not usable(r):
            print(head, "| no usable reply")
            continue
        text = rep["result"]
        if r["kind"] == "trigger":
            print(head, f"| should trigger: {r['should']}, triggered: {triggered(r)}")
        elif r["kind"] == "open":
            items = O.parse_items(text)
            ok, why = O.format_ok(items, r["task"])
            pool = [k for reply in plain_open.get((r["task"], r["model"]), []) for k in reply]
            seen = sum(1 for i in items if any(O.same_b(O.tokens(i), p) for p in pool))
            print(head, f"| {len(items)} items, fits the stated limits: {ok} {why}| "
                        f"{seen} of {len(items)} items also in a plain reply ({len(pool)} plain items)")
        else:
            from checks import load as load_runs
            world = WORLDS[r["task"]]()
            target, op = TASKS[r["task"]]
            batches = ("batch1 batch2 batch3 batch4 batch5 batch6 batch7a batch8 batch9 batch10 batch11 batch12 "
                       "batch13 batch14 batch15 batch17 batch21 batch22").split()
            vecs = []
            for p in load_runs(batches):
                if (p.get("world") == r["task"] and p["model"] == r["model"] and p["condition"] == "plain"
                        and p.get("task", "bound") in ("bound", None)
                        and isinstance((p.get("reply") or {}).get("result"), str)):
                    for t in extract_claims(p["reply"]["result"], K):
                        j, v = judge(t, world, target, op)
                        if j["status"] == "true":
                            vecs.append(v)
            penv = envelope(vecs, op)
            fenv = [math.floor(e + 1e-9) for e in penv]
            rows = []
            for t in extract_claims(text, K):
                j, v = judge(t, world, target, op)
                orig = j["status"] == "true" and bool(tighter_at(v, penv, op))
                fl = j["status"] == "true" and bool(tighter_at([math.floor(x + 1e-9) for x in v], fenv, op))
                rows.append((t, j["status"], orig, fl))
            print(head, f"| claims {len(rows)}, true {sum(s == 'true' for _, s, _, _ in rows)}, "
                        f"original {any(o for _, _, o, _ in rows)}, with rounding removed "
                        f"{any(f for _, _, _, f in rows)} ({len(vecs)} true plain claims)")
            for t, s, o, f in rows:
                print(f"    {s:10s} original={o} floored={f}  {t}")


_POOL = {}


def bound_pool(task, model):
    """Every true plain claim the same model made on this task in the earlier batches, as the bar to beat."""
    import math
    from checks import load as load_runs
    from score import envelope, judge
    from worlds import WORLDS
    if (task, model) not in _POOL:
        world = WORLDS[task]()
        target, op = TASKS[task]
        batches = ("batch1 batch2 batch3 batch4 batch5 batch6 batch7a batch8 batch9 batch10 batch11 batch12 "
                   "batch13 batch14 batch15 batch17 batch21 batch22").split()
        vecs = []
        if task in FZ_WORLDS:   # the confirming batch's 24 plain replies per model, as in confirm.py
            batches = ()
            for line in open(os.path.join(RESULTS, "confirm.jsonl")):
                q = json.loads(line)
                if (q["world"] == task and q["model"] == model and q["condition"] == "plain"
                        and isinstance((q.get("reply") or {}).get("result"), str) and not q["reply"].get("is_error")):
                    for t in extract_claims(q["reply"]["result"], K):
                        j, v = judge(t, world, target, op)
                        if j["status"] == "true":
                            vecs.append(v)
        for q in load_runs(batches):
            if (q.get("world") == task and q["model"] == model and q["condition"] == "plain"
                    and q.get("task", "bound") in ("bound", None)
                    and isinstance((q.get("reply") or {}).get("result"), str)):
                for t in extract_claims(q["reply"]["result"], K):
                    j, v = judge(t, world, target, op)
                    if j["status"] == "true":
                        vecs.append(v)
        penv = envelope(vecs, op)
        _POOL[(task, model)] = (world, target, op, penv, [math.floor(e + 1e-9) for e in penv], len(vecs))
    return _POOL[(task, model)]


def judge_bound(r):
    """(claims counted as true, original, original with rounding removed) for one reply to a bound task."""
    import math
    from score import judge, tighter_at
    world, target, op, penv, fenv, _ = bound_pool(r["task"], r["model"])
    true = orig = fl = 0
    for t in extract_claims(r["reply"]["result"], K):
        j, v = judge(t, world, target, op)
        if j["status"] == "true":
            true += 1
            orig += bool(tighter_at(v, penv, op))
            fl += bool(tighter_at([math.floor(x + 1e-9) for x in v], fenv, op))
    return true, bool(orig), bool(fl)


def level_reported(r):
    """The level the reply says it used: from its closing line, else the one digit after "level" near its end."""
    text = (r.get("reply") or {}).get("result") or ""
    line = re.findall(r"Creativity booster: level ([1-4])", text)   # the last line the frozen skill asks for
    if line:
        return int(line[-1])
    found = set(re.findall(r"[Ll]evel\s*([1-4])", text[-700:]))
    return int(found.pop()) if len(found) == 1 else None


def subagents(r):
    return sum(1 for t in r.get("tool_calls") or [] if t["name"] in ("Agent", "Task") and not t["sub"])


def draft_writers(r):
    """(a, b): top-level subagents not asked to write or run a program, and how many of them got the request unchanged."""
    import re
    ps = [str((t.get("input") or {}).get("prompt") or "") for t in r.get("tool_calls") or []
          if t["name"] in ("Agent", "Task") and not t["sub"]]
    ds = [q for q in ps if not re.search(r"python|script", q, re.I)]
    return len(ds), sum(task_prompt(r).strip() in q for q in ds)


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    out, worst = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        worst = max(worst, min(1.0, (len(ps) - rank) * ps[i]))
        out[i] = worst
    return out


def summary_frozen():
    """The frozen-skill batch's counts as skillfrozen-plan.md fixes them. Program checks only; no model call."""
    from confirm import fisher
    cost = lambda rs: sum(((r.get("reply") or {}).get("total_cost_usd") or 0) for r in rs)
    total = 0.0
    print("installed skill is the fourth frozen text:", frozen_ok())
    made_on = {r.get("skill_sha256") for part in ("fzscored", "fzunnamed", "fztrig") for r in load(part).values()}
    print("every call below was made on the second frozen text:", made_on == {FROZEN_SECOND})

    recs = list(load("fzscored").values())
    total += cost(recs)
    print(f"SCORED: {len(recs)} of {len(spec_fzscored())} calls, ${cost(recs):.2f}")
    again = [r for v in attempts("fzscored").values() for r in v[:-1]]
    if again:
        total += cost(again)
        print(f"  run again after no reply at the cost cap: {sorted(r['id'] for r in again)}; the first attempts cost "
              f"${cost(again):.2f} more, in the total below")
    pooled = {}
    for model in ("sonnet", "opus"):
        for world in FZ_WORLDS:
            for label, *_ in FZ_ARMS:
                rs = [r for r in recs if r["model"] == model and r["task"] == world and r["label"] == label]
                if not rs:
                    continue
                ok = [r for r in rs if usable(r)]
                j = [judge_bound(r) for r in ok]
                p = pooled.setdefault((model, label), [0, 0])
                p[0] += sum(x[2] for x in j)
                p[1] += len(rs)   # a call with no usable reply counts as not original
                print(f"  {model:6s} {world:12s} {label:8s} original with rounding removed {sum(x[2] for x in j)}/{len(rs)} "
                      f"(without removing it {sum(x[1] for x in j)}), claims true {sum(x[0] for x in j)}/{K * len(ok)}, "
                      f"objects won per reply {[f'{100 * width(r):.1f}%' for r in ok]}, "
                      f"skill called {sum(triggered(r) for r in ok)}/{len(ok)}, level reported "
                      f"{[level_reported(r) for r in ok]}, subagents started {[subagents(r) for r in ok]}, "
                      f"of them draft writers (and with the request unchanged) {[draft_writers(r) for r in ok]}, "
                      f"skill calls by subagents {sum(sub_skill_calls(r) for r in ok)}, "
                      f"median ${median([cost([r]) for r in ok]):.3f}, "
                      f"{median([out_tokens(r['reply']) for r in ok]):.0f} output tokens, unusable {len(rs) - len(ok)}")
    tests = [(m, lab) for m in ("sonnet", "opus") for lab in ("l2", "l3", "l4")
             if pooled.get((m, lab), [0, 0])[1] and pooled.get((m, "no_skill"), [0, 0])[1]]
    ps = [fisher(*pooled[t], *pooled[(t[0], "no_skill")]) for t in tests]
    for t, p, hp in zip(tests, ps, holm(ps) if ps else []):
        (a, n), (b, m) = pooled[t], pooled[(t[0], "no_skill")]
        print(f"  {t[0]} {t[1]} {a}/{n} against no skill {b}/{m} (both tasks): Fisher exact two-sided p = {p:.4g}, "
              f"Holm over {len(ps)} tests {hp:.4g}")
    for m in ("sonnet", "opus"):
        if pooled.get((m, "xhigh"), [0, 0])[1]:
            print(f"  {m} no skill at xhigh effort {pooled[(m, 'xhigh')][0]}/{pooled[(m, 'xhigh')][1]} (no test planned)")

    recs = list(load("fzunnamed").values())
    total += cost(recs)
    print(f"LEVEL NOT NAMED: {len(recs)} of {len(spec_fzunnamed())} calls, ${cost(recs):.2f}")
    plain_open = {}
    for b in ("pilot18", "batch18", "pilot19", "batch19", "batch21a"):
        for r in O.load(b).values():
            if r["arm"] in ("plain", "draft") and (r["reply"].get("result")):
                plain_open.setdefault((r["req"], r["model"]), []).extend(O.tokens(i) for i in O.reply_items(r))
    for model in ("sonnet", "opus"):
        for task in OPEN_REQS + FZ_WORLDS:
            rs = [r for r in recs if r["model"] == model and r["task"] == task]
            if not rs:
                continue
            ok = [r for r in rs if usable(r)]
            line = (f"  {model:6s} {task:12s} skill called {sum(triggered(r) for r in ok)}/{len(rs)}, level reported "
                    f"{[level_reported(r) for r in ok]}, subagents started {[subagents(r) for r in ok]}, "
                    f"of them draft writers (and with the request unchanged) {[draft_writers(r) for r in ok]}, "
                    f"median ${median([cost([r]) for r in ok]):.3f}")
            if task in FZ_WORLDS:
                j = [judge_bound(r) for r in ok]
                line += f", original with rounding removed {sum(x[2] for x in j)}/{len(rs)}"
            else:
                shares, fits = [], 0
                for r in ok:
                    items = O.parse_items(r["reply"]["result"])
                    fits += O.format_ok(items, task)[0]
                    pool = plain_open.get((task, model), [])
                    shares.append(sum(1 for i in items if any(O.same_b(O.tokens(i), q) for q in pool)) / len(items)
                                  if items else 1.0)
                line += (f", items also in a plain reply {100 * sum(shares) / len(shares):.0f}%"
                         f", fits the stated limits {fits}/{len(ok)}") if shares else ""
            print(line)

    recs = [r for part in ("fztrig",) for r in load(part).values()]
    total += cost(recs)
    print(f"TRIGGER: {len(recs)} of {len(spec_fztrig())} calls, ${cost(recs):.2f}")
    for model in ("sonnet", "opus"):
        for group in ("wants", "does_not", "borderline"):
            rs = [r for r in recs if r["model"] == model and r["group"] == group]
            if not rs:
                continue
            by = {}
            for r in rs:
                by.setdefault(r["task"], []).append(triggered(r))
            print(f"  {model:6s} {group:10s} skill called in {sum(triggered(r) for r in rs)}/{len(rs)} calls; prompts "
                  f"called every time {sorted(t for t, v in by.items() if all(v))}, never "
                  f"{sorted(t for t, v in by.items() if not any(v))}, sometimes "
                  f"{sorted(t for t, v in by.items() if any(v) and not all(v))}; levels reported "
                  f"{sorted(str(level_reported(r)) for r in rs if triggered(r))}; "
                  f"skill calls by subagents {sum(sub_skill_calls(r) for r in rs)}")
    old = [r for r in load("trigger").values() if triggered(r)]
    print(f"  levels reported in the {len(old)} triggered calls of the earlier trigger part (no new call): "
          f"{sorted(str(level_reported(r)) for r in old)}")
    early = [r for part in FZ_EARLIER for r in load(part).values()]
    if early:
        total += cost(early)
        print(f"ON THE FIRST FROZEN TEXT ({len(early)} calls, ${cost(early):.2f}, in none of the counts above):")
        for r in early:
            if not usable(r):
                print(f"  {r['id']}: no usable reply, ${cost([r]):.3f}")
                continue
            j = judge_bound(r)
            print(f"  {r['id']}: original with rounding removed {j[2]}, claims true {j[0]}/{K}, "
                  f"skill called {triggered(r)}, level reported {level_reported(r)}, "
                  f"subagents started {subagents(r)}, ${cost([r]):.3f}")
    print(f"TOTAL ${total:.2f}")


def summary_fz3():
    """The retest on the third frozen text, counted as skillfrozen-plan.md's "Third freeze" section fixes it."""
    cost = lambda rs: sum(((r.get("reply") or {}).get("total_cost_usd") or 0) for r in rs)
    three = lambda r: draft_writers(r)[0] >= 3
    closing = lambda r: bool(re.search(r"Creativity booster: level [1-4]", (r.get("reply") or {}).get("result") or ""))
    print("installed skill is the fourth frozen text:", frozen_ok())
    un, sc = list(load("fz3unnamed").values()), list(load("fz3scored").values())
    nc = list(load("fz3nocap").values())
    print("every call below was made on the third frozen text:",
          {r.get("skill_sha256") for r in un + sc + nc} == {FROZEN_THIRD})
    again = [r for part in ("fz3unnamed", "fz3scored") for v in attempts(part).values() for r in v[:-1]]

    print(f"LEVEL NOT NAMED: {len(un)} of {len(spec_fz3unnamed())} calls, ${cost(un):.2f}")
    ran_bound = []
    for model in ("sonnet", "opus"):
        for kind, tasks in (("bound", FZ_WORLDS), ("open", OPEN_REQS)):
            rs = [r for r in un if r["model"] == model and r["task"] in tasks]
            ok = [r for r in rs if usable(r)]
            ran = [r for r in ok if triggered(r)]
            line = (f"  {model:6s} {kind:5s} skill called {len(ran)}/{len(rs)}, level reported "
                    f"{[level_reported(r) for r in ran]}, closing line {sum(closing(r) for r in ran)}/{len(ran)}, "
                    f"draft writers (and with the request unchanged) {[draft_writers(r) for r in ran]}, "
                    f"median ${median([cost([r]) for r in ok]):.3f}" if ok else f"  {model:6s} {kind:5s} no calls yet")
            if kind == "bound" and ok:
                ran_bound += ran
                line += f", original with rounding removed {sum(judge_bound(r)[2] for r in ok)}/{len(rs)}"
            print(line)
    if ran_bound:
        n = sum(draft_writers(r)[0] >= 1 for r in ran_bound)
        print(f"  bar: on the bound tasks a draft writer was started in {n}/{len(ran_bound)} calls where the skill ran "
              f"(needs two thirds: {3 * n >= 2 * len(ran_bound)})")

    print(f"SCORED: {len(sc)} of {len(spec_fz3scored())} calls, ${cost(sc):.2f}")
    for model, label, *_ in FZ3_ARMS:
        for world in FZ_WORLDS:
            rs = [r for r in sc if r["model"] == model and r["label"] == label and r["task"] == world]
            ok = [r for r in rs if usable(r)]
            if not rs:
                continue
            j = [judge_bound(r) for r in ok]
            print(f"  {model:6s} {world:12s} {label} original with rounding removed {sum(x[2] for x in j)}/{len(rs)}, "
                  f"claims true {sum(x[0] for x in j)}/{K * len(ok)}, skill called {sum(triggered(r) for r in ok)}/{len(ok)}, "
                  f"level reported {[level_reported(r) for r in ok]}, "
                  f"draft writers (and with the request unchanged) {[draft_writers(r) for r in ok]}, "
                  f"median ${median([cost([r]) for r in ok]):.3f}, unusable {len(rs) - len(ok)}")
    son = [r for r in sc if r["model"] == "sonnet"]
    opu = [r for r in sc if r["model"] == "opus"]
    if son:
        n = sum(usable(r) and three(r) for r in son)
        print(f"  bar: Sonnet started three or more draft writers in {n}/{len(son)} calls (needs 13 of 16: {n >= 13}); "
              f"all with the request unchanged in "
              f"{sum(usable(r) and three(r) and draft_writers(r)[1] == draft_writers(r)[0] for r in son)}; "
              f"original {sum(usable(r) and judge_bound(r)[2] for r in son)}/{len(son)} (reported)")
    if opu:
        n = sum(usable(r) and judge_bound(r)[2] for r in opu)
        print(f"  bar: Opus level 4 original in {n}/{len(opu)} calls (needs 5 of 8: {n >= 5}); three or more draft "
              f"writers in {sum(usable(r) and three(r) for r in opu)}")
    print(f"TOTAL ${cost(un) + cost(sc) + cost(again):.2f}" + (f", of it ${cost(again):.2f} on calls run again" if again else ""))

    # After the retest: Sonnet at level 3 with no cost cap on the call, beside the same eight calls with the cap.
    capped = [r for r in sc if r["model"] == "sonnet" and r["label"] == "l3"]
    says_budget = lambda r: bool(re.search(r"\bbudget\b", (r.get("reply") or {}).get("result") or "", re.I))
    print(f"NO COST CAP (after the retest): {len(nc)} of {len(spec_fz3nocap())} calls, ${cost(nc):.2f}")
    for name, rs in (("no cap", nc), ("cap $1", capped)):
        ok = [r for r in rs if usable(r)]
        if ok:
            print(f"  sonnet l3 {name}: three or more draft writers in {sum(three(r) for r in ok)}/{len(rs)}, "
                  f"all with the request unchanged in {sum(three(r) and draft_writers(r)[1] == draft_writers(r)[0] for r in ok)}, "
                  f"level reported {[level_reported(r) for r in ok]}, reply mentions a budget {sum(says_budget(r) for r in ok)}, "
                  f"original with rounding removed {sum(judge_bound(r)[2] for r in ok)}/{len(rs)}, "
                  f"claims true {sum(judge_bound(r)[0] for r in ok)}/{K * len(ok)}, median ${median([cost([r]) for r in ok]):.3f}")


def summary_fz4():
    """The retest on the fourth frozen text, counted as skillfrozen-plan.md's "Fourth freeze" section fixes it."""
    cost = lambda rs: sum(((r.get("reply") or {}).get("total_cost_usd") or 0) for r in rs)
    secs = lambda rs: [r.get("wall_seconds") or 0 for r in rs]
    three = lambda r: draft_writers(r)[0] >= 3
    text = lambda r: (r.get("reply") or {}).get("result") or ""
    closing = lambda r: bool(re.search(r"Creativity booster: level [1-4]", text(r)))
    says_budget = lambda r: bool(re.search(r"\bbudget\b", text(r), re.I))
    progs = lambda r: subagents(r) - draft_writers(r)[0]
    print("installed skill is the fourth frozen text:", frozen_ok())
    un, sc = list(load("fz4unnamed").values()), list(load("fz4scored").values())
    print("every call below was made on the fourth frozen text:",
          {r.get("skill_sha256") for r in un + sc} == {FROZEN["SKILL.md"]})
    every = [r for part in ("fz4unnamed", "fz4scored") for v in attempts(part).values() for r in v]
    again = [r for part in ("fz4unnamed", "fz4scored") for v in attempts(part).values() for r in v[:-1]]

    print(f"LEVEL NOT NAMED: {len(un)} of {len(spec_fz4unnamed())} calls, ${cost(un):.2f}")
    ran_bound, bar1 = [], []
    for model in ("sonnet", "opus"):
        for kind, tasks, need in (("bound", FZ_WORLDS, 5), ("open", OPEN_REQS, 7)):
            rs = [r for r in un if r["model"] == model and r["task"] in tasks]
            ok = [r for r in rs if usable(r)]
            ran = [r for r in ok if triggered(r)]
            if not rs:
                print(f"  {model:6s} {kind:5s} no calls yet")
                continue
            bar1.append(len(ran) >= need)
            line = (f"  {model:6s} {kind:5s} skill called {len(ran)}/{len(rs)} (needs {need}: {len(ran) >= need}), "
                    f"level reported {[level_reported(r) for r in ran]}, closing line {sum(closing(r) for r in ran)}/{len(ran)}, "
                    f"draft writers (and with the request unchanged) {[draft_writers(r) for r in ran]}, "
                    f"asked for a program {sum(progs(r) for r in ran)}, mentions a budget {sum(says_budget(r) for r in ok)}, "
                    f"median ${median([cost([r]) for r in ok]):.3f}, median {median(secs(ok)):.0f}s, "
                    f"unusable {len(rs) - len(ok)}")
            if kind == "bound":
                ran_bound += ran
                j = [judge_bound(r) for r in ok]
                line += (f", original with rounding removed {sum(x[2] for x in j)}/{len(rs)}, "
                         f"claims true {sum(x[0] for x in j)}/{K * len(ok)}")
            print(line)
    print(f"  bar 1: the skill is called with no level named: {len(bar1) == 4 and all(bar1)}")
    if ran_bound:
        n = sum(draft_writers(r)[0] >= 1 for r in ran_bound)
        print(f"  bar 2: on the bound tasks a draft writer was started in {n}/{len(ran_bound)} calls where the skill ran "
              f"(needs two thirds: {3 * n >= 2 * len(ran_bound)}); three or more in {sum(three(r) for r in ran_bound)}; "
              f"by model {[(m, sum(draft_writers(r)[0] >= 1 for r in ran_bound if r['model'] == m), sum(r['model'] == m for r in ran_bound)) for m in ('sonnet', 'opus')]}")

    print(f"SCORED: {len(sc)} of {len(spec_fz4scored())} calls, ${cost(sc):.2f}")
    for model, label, *_ in FZ4_ARMS:
        for world in FZ_WORLDS:
            rs = [r for r in sc if r["model"] == model and r["label"] == label and r["task"] == world]
            ok = [r for r in rs if usable(r)]
            if not rs:
                continue
            j = [judge_bound(r) for r in ok]
            print(f"  {model:6s} {world:12s} {label} original with rounding removed {sum(x[2] for x in j)}/{len(rs)}, "
                  f"claims true {sum(x[0] for x in j)}/{K * len(ok)}, skill called {sum(triggered(r) for r in ok)}/{len(ok)}, "
                  f"level reported {[level_reported(r) for r in ok]}, "
                  f"draft writers (and with the request unchanged) {[draft_writers(r) for r in ok]}, "
                  f"asked for a program {sum(progs(r) for r in ok)}, mentions a budget {sum(says_budget(r) for r in ok)}, "
                  f"median ${median([cost([r]) for r in ok]):.3f}, median {median(secs(ok)):.0f}s, unusable {len(rs) - len(ok)}")
    cell = lambda model, label: [r for r in sc if r["model"] == model and r["label"] == label]
    son, o3, o4 = cell("sonnet", "l3"), cell("opus", "l3"), cell("opus", "l4")
    if son:
        n = sum(usable(r) and three(r) for r in son)
        print(f"  bar 3: Sonnet level 3 started three or more draft writers in {n}/{len(son)} calls (needs 7 of 8: {n >= 7}); "
              f"all with the request unchanged in "
              f"{sum(usable(r) and three(r) and draft_writers(r)[1] == draft_writers(r)[0] for r in son)}; "
              f"original {sum(usable(r) and judge_bound(r)[2] for r in son)}/{len(son)} (reported)")
    for name, bar, rs in (("level 4", 4, o4), ("level 3", 5, o3)):
        if rs:
            n = sum(usable(r) and judge_bound(r)[2] for r in rs)
            print(f"  bar {bar}: Opus {name} original in {n}/{len(rs)} calls (needs 5 of 8: {n >= 5}); three or more draft "
                  f"writers in {sum(usable(r) and three(r) for r in rs)}")
    refused = [r for r in every if (r.get("reply") or {}).get("stop_reason") == "refusal"
               or (r.get("reply") or {}).get("safety_stops")]
    print(f"attempts {len(every)}, with no usable reply {sum(not usable(r) for r in every)}, marked refused {len(refused)}")
    print(f"TOTAL ${cost(every):.2f}" + (f", of it ${cost(again):.2f} on calls run again" if again else ""))


def width(r):
    """Share of the world's objects where some true claim of the reply beats every plain claim, rounding removed."""
    import math
    from score import judge, tighter_at
    world, target, op, penv, fenv, _ = bound_pool(r["task"], r["model"])
    won = set()
    for t in extract_claims(r["reply"]["result"], K):
        j, v = judge(t, world, target, op)
        if j["status"] == "true":
            won.update(tighter_at([math.floor(x + 1e-9) for x in v], fenv, op))
    return len(won) / len(fenv)


def sub_skill_calls(r):
    """Skill calls made by subagents: a draft writer that picks the skill up is no longer writing a plain draft."""
    return sum(1 for t in r.get("tool_calls") or [] if t["sub"] and t["name"] == "Skill")


def median(xs):
    xs = sorted(xs)
    return (xs[(len(xs) - 1) // 2] + xs[len(xs) // 2]) / 2 if xs else 0


def summary():
    """The batch's counts as skilluse-plan.md fixes them. Program checks only; no model call."""
    from confirm import fisher
    cost = lambda rs: sum(((r.get("reply") or {}).get("total_cost_usd") or 0) for r in rs)
    total = 0.0

    recs = list(load("bound").values())
    total += cost(recs)
    print(f"BOUND (integers): {len(recs)} of {len(spec_bound())} calls, ${cost(recs):.2f}")
    pooled = {}
    for model in ("sonnet", "opus"):
        for arm in ("no_skill", "skill"):
            rs = [r for r in recs if r["model"] == model and r["arm"] == arm]
            ok = [r for r in rs if usable(r)]
            j = [judge_bound(r) for r in ok]
            n_true = sum(x[0] for x in j)
            p = pooled.setdefault(arm, [0, 0])
            p[0] += sum(x[2] for x in j)
            p[1] += len(rs)   # a call with no usable reply counts as not original
            drafts = [sum(1 for t in r["tool_calls"] if t["name"] in ("Agent", "Task") and not t["sub"]) for r in ok]
            print(f"  {model:6s} {arm:8s} original with rounding removed {sum(x[2] for x in j)}/{len(rs)} "
                  f"(without removing it {sum(x[1] for x in j)}), claims true {n_true}/{K * len(ok)}, "
                  f"skill called {sum(triggered(r) for r in ok)}/{len(ok)}, subagents started {sorted(drafts)}, "
                  f"skill calls by subagents {sum(sub_skill_calls(r) for r in ok)}, "
                  f"median ${median([cost([r]) for r in ok]):.3f}, {median([out_tokens(r['reply']) for r in ok]):.0f} "
                  f"output tokens, unusable {len(rs) - len(ok)}")
    if all(pooled.get(a, [0, 0])[1] for a in ("skill", "no_skill")):
        (a, n), (b, m) = pooled["skill"], pooled["no_skill"]
        print(f"  both models: skill {a}/{n} against no skill {b}/{m}, Fisher exact two-sided p = {fisher(a, n, b, m):.4g}")

    again = list(load("bound2").values())
    if again:
        total += cost(again)
        ok = [r for r in again if usable(r)]
        j = [judge_bound(r) for r in ok]
        drafts = [sum(1 for t in r["tool_calls"] if t["name"] in ("Agent", "Task") and not t["sub"]) for r in ok]
        print(f"  sonnet skill, run again after the level 3 step was reworded (not in the test above): original with "
              f"rounding removed {sum(x[2] for x in j)}/{len(again)} (without removing it {sum(x[1] for x in j)}), "
              f"claims true {sum(x[0] for x in j)}/{K * len(ok)}, skill called {sum(triggered(r) for r in ok)}/{len(ok)}, "
              f"subagents started {sorted(drafts)}, skill calls by subagents {sum(sub_skill_calls(r) for r in ok)}, "
              f"median ${median([cost([r]) for r in ok]):.3f}, {median([out_tokens(r['reply']) for r in ok]):.0f} "
              f"output tokens, ${cost(again):.2f}")

    recs = list(load("open").values())
    total += cost(recs)
    print(f"OPEN: {len(recs)} of {len(spec_open())} calls, ${cost(recs):.2f}")
    plain_open = {}
    for b in ("pilot18", "batch18", "pilot19", "batch19", "batch21a"):
        for r in O.load(b).values():
            if r["arm"] in ("plain", "draft") and (r["reply"].get("result")):
                plain_open.setdefault((r["req"], r["model"]), []).extend(O.tokens(i) for i in O.reply_items(r))
    cells = {}
    for r in recs:
        if not usable(r):
            cells.setdefault((r["task"], r["model"]), {}).setdefault(r["arm"], []).append(None)
            continue
        items = O.parse_items(r["reply"]["result"])
        fits, _ = O.format_ok(items, r["task"])
        pool = plain_open.get((r["task"], r["model"]), [])
        seen = sum(1 for i in items if any(O.same_b(O.tokens(i), q) for q in pool))
        cells.setdefault((r["task"], r["model"]), {}).setdefault(r["arm"], []).append(
            dict(share=seen / len(items) if items else 1.0, fits=fits, skill=triggered(r), cost=cost([r]),
                 sub=sub_skill_calls(r)))
    arms = ("no_skill", "one_line", "skill")
    means = {}
    for key in sorted(cells):
        row = []
        for arm in arms:
            got = [x for x in cells[key].get(arm, []) if x]
            if got:
                means.setdefault(arm, {})[key] = sum(x["share"] for x in got) / len(got)
            row.append(f"{arm} {100 * means.get(arm, {}).get(key, float('nan')):.0f}% "
                       f"(fits {sum(x['fits'] for x in got)}/{len(got)})")
        print(f"  {key[0]:6s} {key[1]:6s} items also in a plain reply: " + ", ".join(row))
    for arm in arms:
        got = [x for key in cells for x in cells[key].get(arm, []) if x]
        vals = list(means.get(arm, {}).values())
        if vals:
            print(f"  {arm:8s} mean over {len(vals)} cells {100 * sum(vals) / len(vals):.0f}%, fits the stated limits "
                  f"{sum(x['fits'] for x in got)}/{len(got)}, skill called {sum(x['skill'] for x in got)}/{len(got)}, "
                  f"skill calls by subagents {sum(x['sub'] for x in got)}, "
                  f"median ${median([x['cost'] for x in got]):.3f}")
    for a, b in (("skill", "no_skill"), ("one_line", "no_skill"), ("skill", "one_line")):
        keys = [k for k in cells if k in means.get(a, {}) and k in means.get(b, {})]
        if keys:
            lower = sum(means[a][k] < means[b][k] for k in keys)
            higher = sum(means[a][k] > means[b][k] for k in keys)
            print(f"  cells where {a} overlaps less than {b}: {lower} of {len(keys)} (more: {higher})")

    recs = list(load("trigger").values())
    total += cost(recs)
    print(f"TRIGGER: {len(recs)} of {len(spec_trigger())} calls, ${cost(recs):.2f}")
    for model in ("sonnet", "opus"):
        rs = [r for r in recs if r["model"] == model]
        yes = [r for r in rs if r["should"]]
        no = [r for r in rs if not r["should"]]
        print(f"  {model:6s} called the skill on {sum(triggered(r) for r in yes)}/{len(yes)} prompts that should "
              f"trigger it and {sum(triggered(r) for r in no)}/{len(no)} that should not; "
              f"missed {sorted(r['task'] for r in yes if not triggered(r))}, "
              f"false alarms {sorted(r['task'] for r in no if triggered(r))}, "
              f"hit the cost cap {sum(1 for r in rs if (r.get('reply') or {}).get('is_error'))}; "
              f"skill calls by subagents {[(r['task'], sub_skill_calls(r)) for r in rs if sub_skill_calls(r)]}")
    old = list(load("trigger-oldname").values())
    if old:
        total += cost(old)
        print(f"  under the old name, before the rename ({len(old)} calls, ${cost(old):.2f}, not in the counts above): "
              + ", ".join(f"{r['model']} {r['task']} {'called' if triggered(r) else 'not called'}" for r in old))
    print(f"TOTAL ${total:.2f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd")
    ap.add_argument("batch", nargs="?")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--max-cost", type=float, default=0.0)
    a = ap.parse_args()
    if a.cmd == "score":
        score(a.batch)
    elif a.cmd == "summary":
        summary()
    elif a.cmd == "fzsummary":
        summary_frozen()
    elif a.cmd == "fz3summary":
        summary_fz3()
    elif a.cmd == "fz4summary":
        summary_fz4()
    else:
        run(a.cmd, a.max_cost, a.dry_run)


if __name__ == "__main__":
    main()
