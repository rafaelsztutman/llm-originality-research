# Confirming batch: the plan, written before any call

Written on 9 December 2026, before any model call on the two tasks below. Review round 3 asked for this: the earlier results came from two tasks that were also used to choose the mechanisms, and the drafts shown to the model were the three best plain answers picked by the scorer. This batch runs the main claims once more on two new tasks, with drafts nobody picked, and with the analysis fixed here first.

Status: run on 9 December 2026, as written; the results are in `research.md`. (This line is the only edit made after the first call. It read: "Status: not run. It needs the user's agreement on the calls and the cost.") The runner and the analysis are in `lab/confirm.py`; `python3 -B lab/confirm.py dry` prints every arm's prompt and makes no model call.

## The tasks

Two new worlds, in `lab/worlds.py`. Both were written and tested (`lab/test_lab.py`) before any model call on them, and they will not be changed after the first call.

| World | Objects | Task |
|---|---|---|
| `permutations` | the 5,912 permutations of 1..n for n from 2 to 7 | an upper bound on the longest increasing subsequence |
| `graphs` | the 27,474 connected graphs on the vertex sets {1..n} for n from 3 to 6 | an upper bound on the independence number |

The task text has the same form as in the earlier batches: three bounds per reply, at most 25 symbols each, tested by a program on every object.

A check with bounds written by hand (no model calls) shows both tasks leave room. The best of the textbook bounds, taken together, reaches the best possible bound on 69% of the permutations and 52% of the graphs. Whether the models' plain answers also leave room is not known. If plain answers already reach the best possible bound on a task, or no arm produces a right answer, that task is reported as it came out and is not replaced.

## The arms

Per world and per model (Sonnet 5.5 and Opus 5.5), through `claude -p` with tools off, as in the earlier batches.

| Arm | Replies | Text |
|---|---|---|
| Plain | 24 | the task alone |
| One line | 20 | the skill's level 1 line, word for word |
| Plain at high effort | 20 | the task alone, with `--effort high` |
| Keep going with licensed long shot | 20 | `keep_long_shot` in `lab/prompts.py`, the wording tested in batches 5 to 17 |
| Beat the drafts | 20 | the skill's general level 3 text, word for word, with three plain replies as the attempts |

That is 104 calls per world and model, 416 in all.

- **The drafts are not picked.** Reply number s of the beat-the-drafts arm is shown plain replies s, s+1 and s+2 (counting round after 24) from the same world and model. Each is shown as its three CLAIM lines, whether or not they are right. No program reads them first. A plain reply with no CLAIM line cannot be shown, so the next plain reply takes its place.
- **The control for more thinking is the effort setting.** Two worded controls that asked for a long reply were refused by the safety check in batches 5 and 6, and a third wording would be a way round that refusal, so none is tried. No effort setting gives the length of a keep-going reply: "high" gives about half of it on Opus and the next setting gives more than ten times it. The batch reports the output tokens of each arm next to its result, so the gap can be seen.

## What is counted

- **Right.** A claim is right if the program finds it true on every object. A claim that cannot be read, or has no value somewhere, is wrong.
- **Original.** A reply is original if at least one of its three claims is right and is strictly tighter, on at least one object, than every right plain claim from the 24 plain replies of the same world and model.
- **Rounding removed.** Both targets are whole numbers, so every claim and the plain claims are rounded down before they are compared. This is the main count. The count without rounding is reported beside it.
- **Plain's own rate.** Each plain reply is scored against the other 23.
- **Wrong claims.** The share of claims that are wrong, per arm and model.
- **Cost.** Output tokens and cost per reply, per arm and model.

## What would confirm the earlier results

Each test is Fisher's exact test, two-sided, on replies, with the two worlds pooled: 40 replies per arm and 48 plain replies per model. The four tests are corrected together by Holm's method, and a result counts as confirmed at a corrected p below 0.05, in the stated direction.

| | Claim | Test |
|---|---|---|
| C1 | Keep going gives more original replies than plain on Opus | keep going against plain, Opus |
| C2 | Beat the drafts gives more original replies than plain on Opus, with drafts nobody picked | beat the drafts against plain, Opus |
| C3 | The same on Sonnet | beat the drafts against plain, Sonnet |
| C4 | Keep going does more than raising effort to "high" on Opus | keep going against plain at high effort, Opus |

Two predictions are reported without a test, because "no effect" cannot be shown by a test that fails:

- **One line does nothing on a scored task:** it gives original replies in at most 4 of 40 on each model.
- **Keep going gains little on Sonnet:** it gives original replies in fewer than half of 40.

Every count is also given per world. A claim that holds in the pooled count and goes the other way in one world is reported as not holding across tasks. Each difference is given with a 95% interval.

## Rules for the run

- **Sizes are fixed.** No arm is added, dropped, lengthened or reworded after the first call.
- **Four parts of 104 calls.** Permutations on Sonnet, permutations on Opus, graphs on Sonnet, graphs on Opus, with a report to the user after each. The reports are for cost and for calls that failed. Every later part runs with the same arms and the same analysis whatever the earlier parts show.
- **Failed calls.** A call that did not start, hit its cost cap or timed out is run once more. A call the safety check refused is not run again; it counts as a reply that is not original, and the number of refusals is reported.
- **Wrong claims by Sonnet with drafts.** The earlier batches had 7 wrong claims in 54 for Sonnet with beat the drafts. This batch reports the same figure for the drafts nobody picked, where some of the drafts shown are themselves wrong.

## What this batch cannot show

- Both tasks are bounds, the same kind of task as before. A result here does not carry to constructions, puzzles or open requests.
- "Original" is measured against 24 plain replies from the same model, not against what is known in mathematics.
- "True on every object" is a test on a finite list, not a proof.
- The skill in use (the model reading the skill and doing the steps itself) is a separate batch.
