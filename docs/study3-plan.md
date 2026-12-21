# Third study: the mechanisms on new kinds of task, with the task as the unit

Written on 10 December 2026 (UTC), before any model call on the tasks below.

Status: pilot step 1 was run on 10 December 2026 (UTC) and kept 3 of the 12 tasks, fewer than the 8 the batch needs. By this plan's own rule the batch below is not run as planned. See "The pilot as run" near the end. On 15 December 2026 the user chose a smaller study in its place, and the last section, "Amendment of 15 December 2026", fixes it: where it differs from the sections above, the amendment holds. The amended study has since been run: the Sonnet part on 15 December ("Part (b), as run") and the Opus part on 16 December ("Part (c), as run"), both near the end. The tasks and their checkers are in `lab/families.py`; the runner and the statistics are in `lab/study3.py`. `python3 -B lab/study3.py test` checks both and makes no model call.

## Why

Review round 4 said what the research still lacks:

- **Two tasks, and the task is the real unit.** The confirming batch had two tasks of one kind (bounds in a fixed vocabulary), and three of its four confirmed claims rest on one of them. Tests on replies treat the task as fixed, so they say nothing about a new task.
- **Compute is not separated from the instruction.** No arm was matched on tokens.
- **"Original" is a yes-or-no bar,** with no size in the headline tables.

This study answers the first with more tasks of other kinds and a test over tasks, the second with two controls, and the third with two graded measures.

## What the checks before the plan changed

The project's method asks for a check by something other than recall, and a look at a neighbouring field. Three things came out of it.

- **Six tasks are not enough.** A simulation (no model calls) took the per-task effects seen so far, where a mechanism does a lot on three tasks in five and little or nothing on the other two, and ran the task-level test below, uncorrected. With 6 tasks the test reached p below 0.05 in about a quarter of runs, with 8 in about three quarters, with 10 in nine of ten. Raising the replies per task from 4 to 6 changed little. If half the tasks show nothing, 12 tasks reach it in about seven runs of ten and 8 tasks in three of ten. So the study uses as many tasks as pass the pilot, up to 12, with few replies each.
- **Other fields already know this.** Psychology calls it treating stimuli as fixed: a result tested over participants holds only for the stimuli used, and standard test statistics are inflated (by 50% to 200% in one reanalysis of brain-imaging studies) when the stimuli are not treated as a sample. The remedy is to treat them as a sample. The simulation above agrees with what that field reports: more stimuli buy power, and more responses to each buy little.
- **Width against depth.** A 2026 paper on search with language models shows that under one budget, the ranking of methods changes with how the budget is split between more independent attempts and more work on each. That is the compute question here in another form, so one of the two controls below is "the same tokens spent on more plain replies, keeping the best".

## The candidate tasks

Twelve tasks in six families. Each has three cases. An answer is data (a set, a graph, a list of points, a sequence), never code, and a program checks it and gives it a value. For each case the best value known is recorded with its source.

| Family | Task | Cases | Better is | Best known |
|---|---|---|---|---|
| A. Sets of numbers | `sidon`: a set in 1..N in which no difference occurs twice | N = 50, 100, 200 | more numbers | 9, 12, 17 |
| | `subsetsum`: n numbers whose subsets all have different sums | n = 7, 8, 9 | smaller largest number | 44, 84, 161 |
| B. Graphs and boards | `c4free`: a graph on n vertices with no cycle of length 4 | n = 10, 13, 16 | more edges | 16, 24, 33 |
| | `queens`: equal armies of white and black queens that share no line | boards of 8, 10, 12 | more queens | 9, 14, 21 |
| | `no3line`: points of an n by n grid with no three on a line | n = 8, 10, 12 | more points | 16, 20, 24 |
| C. Shortest derivations | `addchain`: reach a number from 1 by adding earlier numbers | 367, 1019, 2039 | fewer steps | 11, 13, 14 |
| | `sortnet`: a fixed sequence of comparators that sorts n numbers | n = 7, 9, 10 | fewer comparators | 16, 25, 29 |
| D. Worst inputs | `worst`: an order of 1 to 9 on which a stated sorting procedure makes the most comparisons | shell, heap, merge sort | more comparisons | 32, 37, 21 |
| E. Points in a square | `spread`: n points with the largest smallest distance | n = 7, 10, 13 | larger distance | 0.5359, 0.4213, 0.3660 |
| | `heilbronn`: n points with the largest smallest triangle | n = 7, 8, 9 | larger area | 0.0839, 0.0724, 0.0549 |
| F. Longest paths | `snake`: a path in the d-dimensional cube with no shortcuts | d = 5, 6, 7 | longer | 13, 26, 50 |
| | `divchain`: distinct numbers in 1..N, each next to a divisor or a multiple | N = 30, 50, 100 | longer | 26, 41, 77 |

- **Where the best values come from.** Nine tasks [eight: the list that follows has eight sequences; noted 16 December 2026]: the Online Encyclopedia of Integer Sequences, looked up on 10 December (A003022, A276661, A006855, A250000, A000769, A003075, A099155, A337125). `addchain` and `worst`: exact search in `lab/families.py` (every order of 9 numbers; every addition chain). `spread`: proved values, from the table of circle packings in a square. [16 December 2026: the value entered for n = 13 was wrong and was corrected after scoring; see "Part (c), as run".] `heilbronn`: n = 8 is proved and was looked up; n = 7 and n = 9 are the values of Comellas and Yebra (2002) as recalled, not looked up. A numerical search of mine came close to all three and passed none.
- **There is room on every task for a plain construction.** `python3 -B lab/families.py room` prints, per case, the value of a construction made the obvious way (greedy, powers of two, a grid, the binary method) beside the best known. All 36 cases leave a gap. Whether the models' plain answers leave one is what the pilot finds out.
- **None of these was used to choose a mechanism.** The earlier tasks were bounds, conditions, one construction (sets with no three numbers in progression), puzzles and open requests.
- **All twelve are known problems.** Several are famous (Golomb rulers, sorting networks, the Heilbronn problem), and language models have been run on problems like them (FunSearch, AlphaEvolve). A model may recall a best answer. That is one of the things the pilot screens for.

**Considered and left out**

- A worst case for first-fit bin packing: the textbook example is likely to be recalled, and it needs an exact packing solver.
- Fewest 1s needed to write a number with + and ×: the same kind of task as addition chains.
- Tests that catch seeded bugs: the bugs would be mine to write, so the room would be mine to set.
- The hardest starting position of a sliding puzzle: a model cannot work it out, so a better answer would be luck.
- **Flagged, not dropped silently: a family of word puzzles.** It would widen the study most, since everything above is mathematics or computing. It needs a word list as the judge of what counts as a word, and the first study's puzzles of this kind measured a different answer, not a better one. It is left out here and is the user's call.

## The pilot

Its purpose is to choose the tasks by a rule fixed here, and to price the calls. It has two steps, each agreed separately.

**Step 1: plain replies only (72 calls).** Three plain replies per task and model, tools off, as in the earlier batches. A task is kept if, on each model:

1. every pilot call gave a reply, and none cost more than $1.50;
2. some reply was right in at least two of the three cases;
3. in at least two cases, the best right value is short of the best known.

A task that fails on either model is dropped for both, so the two models are compared on the same tasks. The rule reads plain replies only: no mechanism has been run on any task when the tasks are fixed. If fewer than 8 tasks are kept, the batch is not run as planned here and the result goes to the user.

**Step 2: pricing (23 calls).** On the three kept tasks whose plain pilot calls cost most on Opus: one call per arm and model, with the pilot's three plain replies as the drafts, and one call at effort `xhigh` per model on the dearest of the three. These calls show cost, time and refusals. Their answers are not scored until the batch is complete, and they are not part of the batch.

The pilot's plain replies are not reused in the batch. A task is kept because its pilot replies fell short, so the same replies would understate what plain does.

## The batch

Per kept task and model (Sonnet 5.5 and Opus 5.5), through `claude -p` with tools off:

| Arm | Replies | Text |
|---|---|---|
| Plain | 8 | the task alone |
| Plain at effort `high` | 4 | the task alone |
| Keep going with one long shot (the skill's level 2 for a scored task) | 4, Opus only | `keep_general` in `lab/prompts.py`, word for word |
| Beat the drafts (level 3) | 4 | `BEAT` in `lab/openlist.py`, word for word, with three plain replies as the attempts |
| Both (level 4) | 4 | `BOTH_GENERAL` in `lab/prompts.py`, word for word, with three plain replies as the attempts |
| Optional part: plain at effort `xhigh` | 2 on Sonnet, 1 on Opus | the task alone |

With 12 tasks that is 528 calls, and 36 more in the optional part.

- **The drafts are not picked.** Reply s of beat the drafts is shown plain replies s, s+1 and s+2 of the same task and model, as their three CLAIM lines, right or wrong. Reply s of the level 4 arm is shown replies s+4, s+5 and s+6, so the two arms see different drafts. No program reads them first.
- **Keep going alone is run on Opus only.** On Sonnet it gained little in every earlier batch, and level 4 contains it.
- **The checker's report is not in this batch.** It needs a second call that sees a program's report. It stays tested only on bounds.

## What is counted

For each reply and case, the program gives the value of the reply's answer, or nothing if the answer is wrong, missing or refused. If a reply gives two answers for one case, the first counts.

- **Original (the main count, as before).** A reply is original if, in at least one case, it has a right answer strictly better than every right answer for that case in the 8 plain replies of the same task and model. Each plain reply is scored against the other 7.
- **Gap closed (graded).** For each case where the best plain answer is short of the best known: the share of that gap the reply closes, 0 for a wrong answer or one no better than the best plain answer. A reply's figure is the mean over those cases.
- **Beats a plain reply (graded).** The chance that the reply's answer for a case is better than a randomly chosen plain reply's, plus half the chance of a tie, averaged over the cases. A wrong answer loses to a right one. One half means no better than plain.
- **Wrong.** The share of cases with a wrong or missing answer, per arm and model.
- **Cost.** Output tokens and cost per reply, per arm and model, with the draft calls' tokens added for the two arms that use drafts.

## The tests

The unit is the task. For each task, the difference is the arm's share of original replies minus plain's own share on that task. The test is the exact sign-flip test that the mean difference over tasks is zero, two-sided.

| | Claim | Test |
|---|---|---|
| T1 | Beat the drafts gives more original replies than plain on Opus | over tasks, Opus |
| T2 | The same on Sonnet | over tasks, Sonnet |
| T3 | Level 4 gives more original replies than plain on Opus | over tasks, Opus |

The three are corrected together by Holm's method. A claim counts as confirmed at a corrected p below 0.05, in the stated direction.

Reported with a 95% interval over tasks (tasks resampled), and with the same test uncorrected and labelled as such:

- keep going against plain on Opus, and level 4 against plain on Sonnet;
- every arm's gap closed, and its chance of beating a plain reply;
- **the control for more thinking:** each mechanism against plain at effort `high`, and against `xhigh` where the optional part is run, on original replies and on gap closed, with each arm's output tokens beside it;
- **the control for more sampling:** each mechanism against the best of k plain replies, where k is the arm's mean output tokens (drafts included) divided by plain's, rounded, at least 1 and at most 7. The figure is the chance that the reply's answer for a case beats the best of k plain replies, over every choice of k. Keeping the best plain answer per case takes a program, so this control is given more than a user would have, and the comparison is hard on the mechanisms.

Every figure is also given per family and per task. A claim that holds over tasks and comes from one family is reported as not holding across families.

## Rules for the run

- **The tasks are fixed by the pilot's rule,** and the texts, arms and sizes are fixed here. Nothing is added, dropped, lengthened or reworded after the first call of the batch.
- **Parts of about 100 calls,** Sonnet before Opus, with a report to the user after each. The reports are for cost and failed calls. Every later part runs the same way whatever the earlier ones show.
- **Failed calls.** A call that did not start or timed out is run once more. A call the safety check refused is not run again: its cases count as wrong, and refusals are reported per arm.
- **No cost cap on a call,** as in the earlier batches with tools off. The runner's total is the stop. (A cap on each call may be visible to the model: see the last section of `skillfrozen-plan.md`.)
- **No model's opinion is used anywhere.** Every count above comes from a program.

## What this study cannot show

- Every task is a construction with one number as its value, from mathematics or computing. Writing, design and strategy are not here.
- The tasks are kept because plain leaves room on them. The claims are about tasks of that kind, not about tasks plain already answers best.
- "Best known" is the best in the sources named, and for two cases of one task it is from memory.
- Four replies per arm, task and model. A single task's result is weak by itself; the tests are over tasks.
- "Original" is against 8 plain replies from the same model, a lower bar than the 24 of the confirming batch. Plain's own rate on each task is the comparison.
- "Right" is a program's check on the answer given. No answer is checked for being new to mathematics.
- The mechanisms are attached as prompt text and as an arrangement of calls. The skill in use is a separate question, tested in `skillfrozen-plan.md`.

## Sources for the checks

- Fixing the stimulus-as-fixed-effect fallacy in task fMRI: https://pmc.ncbi.nlm.nih.gov/articles/PMC5428747
- Westfall, Kenny and Judd (2014), Statistical power and optimal design in experiments in which samples of participants respond to samples of stimuli, Journal of Experimental Psychology: General 143(5). Found by search; only its abstract was read.
- Evolution or Illusion? Rethinking Evaluation in LLM Evolutionary Search (arXiv 2609.19799): https://www.alphaxiv.org/abs/2609.19799
- Circle packing in a square: https://en.wikipedia.org/wiki/Circle_packing_in_a_square
- Heilbronn triangle problem: https://mathworld.wolfram.com/HeilbronnTriangleProblem.html
- The Online Encyclopedia of Integer Sequences: https://oeis.org

## The pilot as run (10 December 2026, UTC)

Step 1 only: plain replies, tools off. 67 of the 72 calls were made, for $16.04 (Sonnet 36 calls, $5.38; Opus 31 calls, $10.66). The quote was $6 to $10 with a cap of $18. No call was refused or failed. `python3 -B lab/study3.py pilotscore` prints the table below from `results/study3-pilot.jsonl`.

| Task | Sonnet: cases short of the best known | Opus: cases short of the best known | Kept |
|---|---|---|---|
| `sidon` | 0 of 3 | 0 of 3 | no |
| `subsetsum` | 0 of 3 | 0 of 3 | no |
| `c4free` | 0 of 3 | 0 of 3 | no |
| `queens` | 3 of 3 | 1 of 3, and a call cost $1.82 | no |
| `no3line` | 0 of 3, and a call cost $1.72 | not run | no |
| `addchain` | 3 of 3 | 0 of 3 | no |
| `sortnet` | 0 of 3 | 0 of 3 | no |
| `worst` | 2 of 3 | 0 of 3 | no |
| `spread` | 3 of 3 | 2 of 3 | yes |
| `heilbronn` | 3 of 3 | 3 of 3 | yes |
| `snake` | 3 of 3 | 2 of 3 | yes |
| `divchain` | 2 of 3 | 2 of 3 in the one call made | not decided |

- **Plain answers already reach the best known on most of these tasks.** With three plain replies, both models gave the best known answer in every case of five tasks, and Opus did so on two more. Every one of the 201 cases answered was right except one. An obvious construction leaves room on all twelve (`lab/families.py room`); the models' plain answers do not.
- **The three kept tasks come from two families,** points in a square and longest paths. A batch on them could not say anything across families.
- **Two tasks cost far more than the rest.** `no3line` took Sonnet up to 170,000 output tokens in one call, and `queens` took Opus about 90,000. Both fail the cost rule.
- **Two departures from the plan as written.** (1) The Opus run was stopped between calls and the runner changed to skip a task once one of its calls had cost more than $1.50, since the rule had already dropped it. This saved the three Opus calls on `no3line`. The rule for keeping tasks was not changed. (2) The runner's total was set at $17, and it stopped before the last two Opus calls on `divchain`. That task is left undecided: on the calls made it would be kept.
- **What this does not show.** Three replies per task is a small sample. Whether the models reach these answers by recall or by search is not measured. Nothing here says what a mechanism would do.

Step 2 (pricing) was not run. What follows is the user's decision.

## Amendment of 15 December 2026: a Sonnet study on seven tasks, and Opus described on its kept tasks

Written before any pricing or batch call, and before any mechanism has been run on these tasks. Since the pilot, nothing has been run.

**the user's decision (15 December 2026).** The batch as planned needs 8 tasks kept on both models and has 3. Of the ways on, the user chose two, on one condition: every answer is checked by a program, with no reading or rating by a person or a model. Both parts below meet it; the checkers are the ones in `lab/families.py`, unchanged.

**What changes, and what does not.** The rule for keeping a task is unchanged. What changes is that it is no longer required to hold on both models at once, so the two models are no longer compared on the same tasks. The texts, the arms, the number of replies per arm, the drafts, what is counted and the rules for the run stay as written above, except where this section says otherwise.

### Part (b): Sonnet on the seven tasks where its plain replies leave room

- **Tasks.** The pilot's rule read on Sonnet's pilot replies alone keeps 7 tasks in five families: `queens` (B), `addchain` (C), `worst` (D), `spread` and `heilbronn` (E), `snake` and `divchain` (F). `python3 -B lab/study3.py tasks` prints them from the pilot's file.
- **Arms per task:** plain 8, plain at effort `high` 4, beat the drafts 4, both (level 4) 4. That is 20 calls a task and 140 in all. Keep going alone is not run on Sonnet, as planned.
- **Optional part:** plain at effort `xhigh`, 2 per task, 14 calls. It is agreed separately, after the 140.
- **One planned test: T2.** Beat the drafts gives more original replies than plain on Sonnet, by the exact two-sided sign-flip test over the 7 tasks. T1 and T3 are withdrawn (see part (c)), so T2 is the only test that can confirm a claim, and no correction applies. It counts as confirmed at p below 0.05 with a positive mean difference.
- **What 7 tasks can show.** The smallest p the test can give with 7 tasks is 2 in 128, about 0.016. The plan's own simulation put the chance of reaching p below 0.05 at about a quarter with 6 tasks and about three quarters with 8, for effects like the earlier ones; 7 tasks lie between and were not simulated. A result short of 0.05 would therefore not show that the mechanism does nothing.
- **Everything else is reported uncorrected and labelled so,** as in "The tests": level 4 against plain, gap closed, the chance of beating a plain reply, the control for more thinking and the control for more sampling, per family and per task.

### Part (c): Opus on the tasks kept on both models, described only

- **Tasks.** `spread`, `heilbronn` and `snake`, and `divchain` as a fourth if its two outstanding Opus pilot calls keep it by the unchanged rule. Those two calls finish pilot step 1 as planned and are run first.
- **Arms per task:** plain 8, plain at effort `high` 4, keep going 4, beat the drafts 4, both 4. That is 24 calls a task: 72 calls with three tasks, 96 with four.
- **No test confirms anything here.** T1 and T3 are withdrawn. With 3 tasks the sign-flip test cannot go below p = 0.25, and with 4 below 0.125, and the tasks come from two families. The same figures as in part (b) are printed for Opus, per task and per family, as a description. No claim across families is made from them.
- **Effort `xhigh` is not run on Opus,** neither in the pricing step nor as an optional part. Earlier Opus calls at `xhigh` cost $1.84 to $3.20 each, and with three or four tasks they would add cost without a test to feed. (The plan above had 1 per task. This is the one place where the amendment drops calls; the user can put them back before the first Opus call of the batch.)

### The pricing step, as amended

Step 2 above was written for one shared set of tasks. In its place: for each model, on its own three dearest tasks by its plain pilot calls, one call per arm other than plain, with the pilot's three plain replies as the drafts; and on Sonnet one call at effort `xhigh` on the dearest. That is 10 Sonnet calls (`divchain`, `snake`, `spread`) and 12 Opus calls (`snake`, `spread` and `heilbronn`, or the three dearest of four if `divchain` is kept): 22 in all, after the 2 Opus pilot calls. As before, these calls show cost, time and refusals, their answers are not scored until the batch is complete, and they are not part of the batch.

### Rules for the run, made exact

The rules above stand. These points were open and are fixed here, before the first call.

- **Order.** Part (b) is run before part (c). In each, the 8 plain replies of a task are complete (a reply, a refusal, or two failed runs) before the task's other arms start, since those arms draw their drafts from them. The plain replies of the batch are new; the pilot's are not reused.
- **Failed calls.** A call with no reply that was not refused is run once more, and never a third time. A refused call is not run again. Both count as wrong in every case and stay in every count.
- **The subscription's limit.** A call stopped because the plan's usage limit was reached is not a run of that call: the runner stops, and the call is run when the limit has reset. This is not a second chance at an answer, since such a call returns none.
- **Three failed calls in a row stop the runner,** whatever the cause, and the stop is reported to the user before anything more is run.
- **Time.** A pricing or batch call may run for 3,600 seconds (the pilot's limit was 1,800; its longest call took 1,112).
- **Drafts.** If fewer than three plain replies of a task and model end with CLAIM lines, the two arms that need drafts cannot be run on it. This would be reported and that task and model left out of every comparison, with the reason. It did not happen in the pilot, where every reply had them.
- **The control for more sampling: k is worked out per task and model,** from that task's mean output tokens in the arm (drafts included) and in plain. The section above did not say at which level.
- **Reports during the run** give calls made, failed and refused, cost, output tokens and time. No answer is scored until every call of a model's part is complete. `python3 -B lab/study3report.py status` prints the first and `score` refuses to print the second before then.

### What this amended study cannot show, beyond the list above

- **Nothing about Opus across families,** and no comparison of the two models on the same tasks.
- **The Sonnet claim is about tasks where Sonnet's plain replies leave room.** Seven of twelve passed that rule. On two of the seven (`addchain` and `worst`) Opus's plain replies already reach the best known in every case, and `queens` is in the set although it was dropped for Opus.
- **The Sonnet set was fixed after the pilot's replies on both models had been seen,** though by the rule written before them and read on plain replies only. Which model's replies the rule reads is the one thing chosen afterwards.
- **With one test on 7 tasks, a null result is weak evidence,** as said above.

### The pilot's last calls and the pricing step, as run (15 December 2026)

- **`divchain` is kept on Opus.** Its two outstanding pilot calls replied ($0.71), and the unchanged rule keeps it. Part (c) is therefore 4 tasks and 96 calls. The pilot is complete at 69 calls, $16.75.
- **Pricing: 22 calls, $18.93,** on `divchain`, `snake` and `spread` for each model. 20 replied. 2 were refused by the safety check, both on `divchain`: the Sonnet call at effort `xhigh` and the Opus level 4 call. Neither was run again.
- **No answer of the pricing step was scored.** Only cost, time, output tokens and refusals were read. Nothing in this plan was changed after them.

### Part (b), as run (15 December 2026)

- **140 calls, $39.60, in two parts (100 and 40).** Every call replied on its first run. The optional calls at effort `xhigh` were not run.
- **T2: confirmed.** Mean difference 0.55 over 7 tasks, p = 0.031. Per family it was positive in four and zero in one (`worst`), so by this plan's wording it did not hold across families.
- **No departure from the plan.** Scoring ran once, after the last call. Results: `decision-log.md`, "Third study, part (b)".

### Part (c): a departure, decided before any Opus answer was scored (16 December 2026)

- **The quote failed.** 68 of the 96 calls cost $79.37 against a quote of $67 to $88 for all 96; `heilbronn`, which the pricing step had not covered, cost $41.47 for 16 calls.
- **the user's decision:** finish `divchain` and stop. The 12 remaining calls on `snake` (keep going, beat the drafts, level 4) are not run. Opus is described on 3 tasks in two families: `spread`, `heilbronn`, `divchain`.
- **What was known when this was decided:** costs, times and refusals only. No Opus reply of the batch had been scored.
- **The optional Sonnet calls at effort `xhigh` are not run.**

### Part (c), as run (16 December 2026)

- **72 calls on 3 tasks, $83.97** (`spread`, `heilbronn`, `divchain`); with `snake`'s 8 plain replies and 4 at effort `high`, which are in the records and in no figure, 84 calls and $96.53. 64 replied and 8 were refused; none failed otherwise.
- **`divchain` stopped once on three refusals in a row** (keep going). By the rule above the stop was reported to the user, who agreed the last 7 calls.
- **Scoring ran once, after the last call,** with `python3 -B lab/study3report.py score --model opus --drop snake`. Every Opus figure is descriptive; no test was made. Results: `decision-log.md`, "Third study, part (c)".
- **Original replies:** plain 2 of 24, effort `high` 5 of 12, keep going 4 of 12, beat the drafts 9 of 12, level 4 8 of 12. Beat the drafts and level 4 used about 2.2 and 1.8 times the output tokens of effort `high`, drafts counted, so this plan's control for more thinking does not separate them from more tokens on Opus.

### A reference value corrected after scoring (16 December 2026)

- **What was wrong.** `lab/families.py` gave the best possible value of `spread`, n = 13, as (√3 − 1) / 2 = 0.366025. An Opus reply of part (c) reached 0.366070, which showed the value could not be the best. Specht's table (packomania.com/csq/csq.html) gives 0.366096007696; the file now has it.
- **This is a change to the bench made after answers were scored,** and it is recorded as one. It corrects a fact and was forced by a checked answer, not chosen for its effect.
- **What it touches.** Only "gap closed" on `spread`, for both models. Sonnet's figures moved in the third decimal. Opus's gap closed for beat the drafts went from 2.42 (impossible) to 0.40. Original replies, "beats a plain reply", the control for more sampling and T2 do not use reference values and did not change.
- **The other references.** No checked value of the pilot, the pricing step or the batch (912 values) is better than its task's reference. `heilbronn`'s n = 7 and n = 9 references are still as recalled and not looked up, so gap closed on `heilbronn` is against the best known to this file, not a proved best.


## Follow-up runs after review round 5 (written 16 December 2026, before any of their calls)

Review round 5 named two cells the study had not run. The user agreed to both on 16 December ("let's try do it all"), at the costs the reviewers gave. Both are additions made after the batch was scored, and are labelled so wherever they are reported. Code: `lab/study3follow.py`. Records: `results/study3-follow.jsonl`. The batch's records are not touched.

### Follow-up A: beat the drafts at effort `high`, Sonnet, 28 calls

- **Why.** On Sonnet a plain request at effort `high` did as well as beat the drafts (23 of 28 original replies against 19 of 28). No mechanism was run at effort `high`, so the study cannot say whether the mechanism adds anything on top of the effort.
- **What is run.** The beat-the-drafts prompt at `--effort high`, 4 calls on each of Sonnet's 7 tasks. Call s is shown the same three drafts as the batch's beat-the-drafts call s, word for word, so only the effort differs.
- **One test, fixed now (T3).** Per task, the share of original replies with beat the drafts at effort `high`, minus the share with plain at effort `high`. Exact two-sided sign-flip test over the 7 tasks, with the interval from inverting that test. It is a planned follow-up and not part of the plan's confirmatory family, which stays T2 alone. This T3 is a new test that reuses the label: the first T3 (level 4 against plain on Opus, above) was withdrawn on 15 December and never run as a test, and the scorer's output calls this one T3.
- **How it will be read, fixed now.** Plain at effort `high` is already at 23 of 28, so there is little room above it on this measure. A positive difference with p below 0.05: the mechanism adds to the effort. A difference whose interval includes zero: not shown to add, and the document says so without softening. A negative difference with p below 0.05: the drafts hurt at effort `high`.
- **Described beside it:** gap closed (plain at effort `high` is at 0.50, so it has room), wrong answers, tokens and cost with the drafts counted, the same differences against beat the drafts at default effort, and the figure against keeping the best of k plain replies, read against one half.
- **"Original"** is judged against the batch's 8 plain replies of the task, by the plan's rule, as for every other arm.

### Follow-up B: a plain request at effort `xhigh`, Opus, 12 calls

- **Why.** On Opus beat the drafts and level 4 gave more original replies than plain at effort `high` but used about twice its tokens. There is no plain arm near their tokens.
- **What is run.** The plain prompt at `--effort xhigh`, 4 calls on each of the three reported tasks (`spread`, `heilbronn`, `divchain`).
- **Descriptive only,** as everything on Opus is: 3 tasks, no test's p-value is a finding. Reported: original replies, gap closed, tokens, cost, refusals, beside the batch's arms.
- **A call is given up after 7,200 seconds,** not 3,600, since a call that is cut off is paid for and leaves no record of its cost.

### Rules for both

- **The plan's rules for the run hold:** a refused call is not run again and counts as not original; a failed call is run once more; the run stops at the subscription's limit and after three failed calls in a row.
- **Cost caps:** $30 for A and $80 for B. Each starts with a few calls on different tasks to check the price, since both are kinds of call not yet measured. If B's first calls show that 12 calls cannot fit under $80, or are refused, B stops and is brought back to the user.
- **Scoring runs once per follow-up, after its last call.** `python3 -B lab/study3follow.py score`.

### The follow-ups as run (16 and 17 December 2026)

- **B was stopped after its 2 price-check calls, by its own rule.** Both were refused by the safety check, after 143,000 and 166,000 output tokens ($2.91 and $3.37, $6.28 in all). The other 10 calls were not started, and nothing of B is scored.
- **A was run in full: 28 calls, 23 replies, 5 refused, $39.82 recorded.** Two `queens` calls timed out at 3,600 seconds and replied when run once more, as the rules allow.
- **Departure, cost: A's cap of $30 was passed, each time on the user's word.** The first 14 calls cost $17.39, about twice the quote. The user answered "go ahead and finish" to a revised figure of $40 to $50 for A (cap of $45 recorded for A and B together), then "sounds good" to a cap of $48 for the last 2 calls. A and B recorded $46.10 over 32 calls made.
- **Departure, cost not recorded.** The two timed-out calls, and up to three calls cut off when the session ended the first run at two hours, left no record of their cost. That is perhaps $10 to $15 of usage on top of the recorded figure. Later runs were detached from the session.
- **Departure, the last call's guard.** The runner holds back the price of the dearest call seen ($4.83) before it starts a call, so it would not start the last `divchain` call under $48. That call was run with the runner's cap set to $50.40 and stopped by hand if it passed 1,500 seconds, which holds $48. It replied in 398 seconds for $0.55.
- **No departure in what was run or how it is scored.** Same prompts, drafts, tasks, time limit and rules as written above. Scored once, after the last call: `results/study3-follow-score.txt` and `.json`.
- **T3, read by the rule fixed above: beat the drafts at effort `high` is not shown to add to effort `high`.** Original replies in 23 of 28 calls against 23 of 28 for plain at effort `high`: mean difference per task 0.00, p = 1.00, interval −0.38 to 0.25. By task: `queens`, `snake` and `divchain` +0.25, `heilbronn` −0.75, the other three 0.
- **Described beside it.** Gap closed 0.61 against 0.50 (difference 0.11, p = 0.44, interval −0.03 to 0.29). All 5 misses are refusals (`heilbronn` 3, `queens` 1, `snake` 1, after 280,000 to 476,000 output tokens); every reply given was original. Plain at effort `high` had no refusal. Tokens with drafts 161,000 a call against 60,000, and cost $1.64 against $0.60. Against beat the drafts at default effort: original +0.14 (p = 0.63), gap closed +0.26 (p = 0.25). Against keeping the best of 7 plain replies: 0.69, which is 0.19 above one half (p = 0.13).
