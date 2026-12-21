# The skill in use: the plan, written before any call

Written on 9 December 2026, before any call of this batch. Review round 3 asked for it: every earlier batch attached a tested text to a prompt, and nobody had run the installed skill and counted what it does. This batch runs the skill as a person would, inside Claude Code, and checks three things with programs: whether it makes a scored answer better, whether it moves an open answer away from the usual one, and whether it starts when it should and stays quiet when it should not.

Status: run on 9 December 2026; the results are in `research.md`, and the changes made during the run are dated in the last sections. (This line read: "Status: not run. It needs the user's agreement on the calls and the cost.") The runner and the scoring are in `lab/skilluse.py`; the trigger prompts are in `lab/triggers.py`, approved by the user on 9 December before any call.

## The setup

Each call is `claude -p` with Claude Code's own system prompt, on Sonnet 5.5 or Opus 5.5.

- **The skill** is the installed copy of `skill/creativity-engine`. It is not changed while the batch runs. (It was changed once, after the six-call check; see the last section.)
- **The tools** are the skill tool, file reading and subagents. There is no shell, so the model cannot run a program to search for answers.
- **No-skill calls** run the same way with skills switched off, so the two differ only in the skill.
- **Other skills.** The machine has other skills installed, and they stay available. Each call's record says how many were loaded.
- A four-call pilot on 9 December priced the skill calls. It is not part of the counts below.

## The three parts

| Part | Calls | What is sent |
|---|---|---|
| Bound | 24 | The divisor bound on the integers 2 to 20,000. Per model: 6 calls with no skill, and 6 with the request followed by "Use the creativity-engine skill, level 3." |
| Open | 54 | Three open requests (names, uses, gifts). Per request and model, 3 calls each of: no skill; no skill, with the one line "Give unusual answers that most people would not think of."; and the request followed by "Use the creativity-engine skill, level 2." |
| Trigger | 40 | The 20 prompts in `lab/triggers.py`, each sent once to each model with nothing that names the skill. Ten are requests the skill's description covers, and ten are near misses where the usual answer is wanted. |

That is 118 calls.

## What is measured

Every measure is a program's. No model and no person rates an answer.

- **Bound: original replies with rounding removed.** A reply is original if at least one of its three claims is right and is strictly tighter, on at least one integer, than every right claim the same model made under the plain prompt in the earlier batches, with all bounds rounded down. The count without rounding is given beside it. A call with no usable reply counts as not original.
- **Bound: what the skill did.** Whether the skill was called, how many draft subagents were started, how many claims were right, and the cost and output tokens of each call.
- **Open: items also in a plain reply.** The share of a reply's items that match an item in the same model's plain replies to the same request in the earlier batches, as in those batches.
- **Open: stated limits.** Whether the reply keeps the request's number of items and its word limit.
- **Trigger: whether the skill was called.** A call counts if the main session calls the skill tool with this skill. A call that hits its cost cap still counts, because the skill call is read from the call's record.

## What would count as support

- **Bound.** The skill at level 3 gives more original replies than no skill, both models pooled (12 against 12), by Fisher's exact test, two-sided, at p below 0.05. The count is also given per model. On Sonnet the pilot's one reply was original only through rounding, so the Sonnet count may be low.
- **Open.** The comparison is over the six request-and-model cells, each cell's figure being the mean of its three replies. The skill at level 2 overlaps less with plain replies than no skill does in all six cells (two-sided sign test, p = 0.03); anything less is reported as not shown. The skill against the one line is given without a test: the earlier batches found them alike.
- **Trigger.** No test. The bar, set here in advance, is that each model calls the skill on at least 8 of the 10 prompts that should trigger it and on at most 1 of the 10 that should not. Every miss and every false alarm is listed by prompt.

## Rules for the run

- **A six-call cost check first.** Two kinds of call have not been priced: a call with skills switched off, and a call that is not told to use the skill. The first six calls are one no-skill bound call per model and trigger prompts t01 and n01 on each model. They are part of the batch and are run once, like every other call. The cost of the rest is quoted to the user after them.
- **Then the three parts,** bound, open and trigger, with a report to the user after each. The reports are for cost and for calls that failed. Every part runs with the same calls and the same scoring whatever an earlier part shows.
- **Sizes are fixed.** No call is added to a part after its results are seen.
- **Failed calls.** A call that did not start, hit its cost cap or timed out is run once more, except a trigger call that hit its cap. A call the safety check refused is not run again; it counts against the skill, and the number of refusals is reported.
- **Subscription only.** `claude -p` on the subscription, with no API key set.

## Limits known in advance

- **One run per trigger prompt and model,** and the prompts were written by the author of the skill's description.
- **The bound task is an old one.** It is one of the tasks the mechanisms were chosen on. The confirming batch (`confirm-plan.md`) is the test on new tasks; this batch asks whether the installed skill does what the tested texts did.
- **Bound and open name the skill and the level.** Only the trigger part tests whether the skill starts unasked.
- **Open requests are measured for difference only.** Whether a different answer is a better one is the asker's to judge.
- **Small.** Six replies per arm and model on the bound task, three per cell on open requests.

## Changed after the six-call check (9 December 2026)

One change was made after the first six calls and before any other call, with the user's agreement. Nothing above was edited except the pointer to this section.

- **What the check showed.** On trigger prompt t01, Opus called the skill and gave its three draft writers the request unchanged, as the skill's level 3 step said. The request itself matches the skill's description, so the draft writers called the skill too and started draft writers of their own, three levels deep: 21 subagent calls and $1.04 for five names. Sonnet did not do this on the same prompt.
- **The change.** One sentence in the skill's level 3 step: each draft writer gets the request followed by "Answer this directly, without using any skill or starting any subagent. Reply with your final answer only." The skill's description is unchanged.
- **What it touches.** The two no-skill bound calls and the two should-not trigger calls of the check do not involve the skill's text. The two t01 trigger calls stand as run: whether the skill was called depends on the description alone. Every call that names the skill, and the 36 remaining trigger calls, run with the changed skill.
- **One count added.** For every call, the number of skill calls made by subagents. With the change it should be zero; the Opus t01 call of the check had 6.
- **Costs.** The remaining 112 calls are likely to cost about $20; the cap for the batch stays $30.

## Renamed after the bound part (9 December 2026)

On the user's request the skill was renamed from creativity-engine to creativity-booster after the bound part had run and before the open and trigger parts. The text above keeps the old name, because that is what the plan said when it was written.

- **What changed.** The skill's name, its folder and the installed copy. Its description and its instructions are word for word the same.
- **Bound part.** All 24 calls ran under the old name, and the skill calls asked for it by that name.
- **Open part.** The 18 skill calls ask for it as "Use the creativity-booster skill, level 2."
- **Trigger part.** A model sees a skill's name beside its description, so the name can bear on whether the skill starts. The four trigger calls of the six-call check ran under the old name. They are kept in the record, and the same four prompts are run again under the new name, so that all 40 trigger calls counted are on the name that ships. The four old ones are reported beside them.

## Level 3 line reworded, and Sonnet's six run again (9 December 2026)

Made after the bound part, with the user's agreement.

- **What the bound part showed.** In all six of its level 3 calls Sonnet called the skill and then started no draft writers, and said so in each reply. Before the change made after the six-call check it had started three in both calls where it ran level 3. The likely cause, not proven, is that change's wording: it put a quoted command in the skill, meant for the draft writers, and Sonnet took it as addressed to itself. Opus started its three drafts in all six calls.
- **The change.** The same step now says that starting the three draft writers is the reader's own job, and describes the line to give them without quoting a command. The skill's description is unchanged.
- **The rerun.** Sonnet's six level 3 bound calls are run once more with the reworded skill, as a separate set (`results/skilluse-bound2.jsonl`). The first six stay in the record and in the planned test, which is not recomputed with the new six. The new six are reported beside them, with how many draft writers each call started.
- **What else runs with the reworded skill.** The open part (level 2, no drafts) and the whole trigger part.
