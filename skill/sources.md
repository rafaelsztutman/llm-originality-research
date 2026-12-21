# The skill: where each claim comes from

Updated 8 December 2026, after batch 19 and the cross-tests (decision 13); the sections on the third study and its follow-ups were added on 16 and 17 December 2026, and the skill's text was changed on 17 December (the fourth frozen text, seven changes, retested in 54 calls; see the paragraph on it below). The skill in `creativity-booster/` combines two studies, called Lab 1 and Lab 2 here. This file labels each claim in it by lab, with the numbers it rests on and what is untested. The third study ran the skill's mechanisms on new kinds of task. It and its follow-ups led to the fourth text of the skill, changed on 17 December; what the study supports and what it qualifies is in its section. This file is not part of the skill.

- **Lab 1:** the first study, `first-study/framework.md`. Its Claude evidence comes from 11 puzzles with program checkers (retrieval, placement, altered classics), usually 5 answers per puzzle per model, on Sonnet 5.5 and Opus 5.5, with one screen on Haiku 5.5. It measured **leaving the default answer while staying valid**.
- **Lab 2:** the second study, `decision-log.md` and `mechanisms.md`, 19 batches. It measured **beating every plain answer on at least one case while right on every case**, and on five open requests, **the share of a reply's items also found in unseen plain replies** (overlap) and **the share also found in another reply of the same arm** (repetition).
- **Cross-tests:** decision 13 in `decision-log.md`. Run 1 put this skill's texts on Lab 1's puzzles (660 calls with the chains). Run 2 put the critic text on Lab 2's two bound tasks (48 calls).

Figures are given as Sonnet / Opus unless marked.

## Contents

- Claims and their sources
- Where the labs agree
- How the disagreement was settled
- What changed after the cross-tests
- What is still untested
- A correction
- What changed after the frozen-skill batch
- What the third study adds (16 December 2026)

## Claims and their sources

| Claim in the skill | Source | What it rests on | Limit |
|---|---|---|---|
| Material to beat is strong for "better" | Lab 2 | Beat the drafts original in Opus 18 of 18 and Sonnet 15 of 18 answers; 22 of 24 against plain answers it never saw; plain 1 of 48 and 0 of 48 | Gains are reliable but usually modest in size |
| Material to beat is strong for "different" | Lab 2, cross-test | Batch 18: overlap fell from 69% to 6% and from 78% to 14%. Puzzles: beyond known answers in 14 / 13 of 20, plain 0 of 40 / 0 of 39, right 98% / 100% | Short lists and short puzzle answers; the drafts came from the plain pool |
| Candidates and a critic are strong for "different" | Lab 1, Lab 2, cross-test | Lab 1's written-steps form: valid and non-default 58% / 55%, plain 12% / 5%. Batch 19, final answer only: overlap 18% / 14%, lower than keep going in 10 of 10 cells (two-sided sign test, p = 0.002). Puzzles, final answer only: beyond known 20 / 19 of 20, right 100% / 98% | Quality and fit unmeasured; "beyond known" covers 4 puzzles |
| Candidates and a critic do nothing for "better" | Lab 2, cross-test | Run 2: 0 of 12 original on each model, in both wordings. Batch 3's one-paragraph version: 0 of 12 / 2 of 12 | Two bound tasks |
| For "different", candidates and a critic (level 2) is about as good as level 3 | Lab 2, cross-test | Batch 19: critic against beat the drafts, lower in 3 cells and higher in 6, one tie (two-sided, p = 0.51). Puzzles: critic 20 / 19 of 20 beyond known, beat the drafts 14 / 13 | No clear difference on lists; small samples |
| Names are where candidates and a critic (level 2) fell short | Lab 2 | Batch 19, names request: critic overlap 50% / 37%, 0 to 22% on the other four requests; beat the drafts 0% on names in batch 18 | One request |
| Rounds of work are strong for "better" on Opus, weaker on Sonnet | Lab 2 | Keep going with long shot: Opus 20 of 24, Sonnet 9 of 24 (4 of 24 with rounding removed), 2 wrong claims of 144 | Did not carry over to constructions on Sonnet; untested there on Opus (declined calls) |
| Rounds of work do little for "different" | Lab 2, cross-test | Batch 18: overlap fell only to 51% / 63%. Puzzles: beyond known 2 / 4 of 20 | The final-answer-only wording |
| A checker's report is strong for "better" | Lab 2 | Opus 12 of 12, Sonnet 7 of 12 (4 of 12 with rounding removed), no wrong claims in 72 | Did nothing on Sonnet on constructions |
| The final-answer-only wording of the critic works | Lab 2, cross-test | Batch 19: overlap 18% / 14% against 6% / 10% with the steps written out (p = 0.38), at a fifth of the cost on Sonnet and under half on Opus. Puzzles: 20 / 19 of 20 beyond known against 17 / 16 for Lab 1's written, chained form, at a third of the cost per call | Written steps do give more variety across runs (repetition 21% / 14% against 44% / 49%) |
| Worked candidates, not kinds | Lab 1 | First one-call form fell back to the plain default on the points puzzle (6 of 10 Sonnet, 2 of 5 Opus); the reworded form did not | Three wording changes went in together, so their separate effects are unknown |
| Discard the famous, not only the first that comes to mind | Lab 1 | First one-call form on Opus: 55% of answers beyond the known list, against 95% for two calls; reworded form 80% | Same: changes not separated |
| List and choose in one context | Lab 1 | One-call form: 165 of 165 valid on Sonnet and Opus; two-call form 93% and 96% | — |
| Check the unfamiliar | Lab 1 | 6 of 110 reworded-form answers were words the word list rejects | Partly the checker: the word list is old |
| If the request has one correct answer, give it | Lab 1, cross-test | Altered classics right in 40 of 40 (Lab 1); critic, beat the drafts and both chains at most 1 wrong of 40 on the one-answer puzzles | — |
| One run settles on one new answer and repeats it | Lab 1, Lab 2, cross-test | Puzzles: different answers per five 1.8 / 2.5 for single critic calls; Sonnet gave the same word five times on one puzzle. Batch 19: repetition 44% / 49% | — |
| Answers already given make repeated answers differ | Lab 1, Lab 2, cross-test | Batch 19: repetition 0% / 0% in both chains, overlap 4% / 5% and 3% / 2%. Puzzles: different answers per five 4.8 / 4.2 (critic chain) and 4.8 / 4.8 (beat chain), right 96 to 100% | A chain of runs, each seeing the earlier ones. On Sonnet the critic chain reached beyond known less often than single calls (15 against 20 of 20) |
| Ask to beat, never only to differ | Cross-test | Exclusion only: right 82% / 85%; on the four one-answer puzzles 18 wrong of 40, against 1 of 40 for the two chains and none for beat the drafts. Beyond known only 5 / 1 of 20 | Lab 1's Haiku screen pointed the same way (18% valid without a check, 70% with) |
| On open requests beat the drafts works mostly by avoidance | Lab 2 | Batch 19: exclusion only matched it on overlap (8% / 18% against 6% / 14%, p = 0.75) but its replies repeat each other more (52% / 63% against 37% / 48%) | This measure only |
| Start the draft writers yourself, and tell each to write on its own with no skill and no subagents | Skill in use | Check and bound part of 9 December (`results/skilluse-*.jsonl`): given the request unchanged, Opus's draft writers called the skill and started their own drafts (21 subagent calls, $1.04 for one names request); a quoted command added to stop that made Sonnet skip its drafts in 6 of 6 calls; after the rewording Sonnet started them in 4 of 6 | Few calls; after the fixes only two triggered calls made drafts |
| Do not skip the drafts to save time, tokens or cost | Skill in use | The first check of the frozen-skill batch, 9 December (`results/skilluse-fz1scored.jsonl`): asked for level 4, Sonnet made no drafts and said it had "no budget for it"; in the first run it skipped them in 2 of 6 level 3 calls after the rewording | Added after one call; where the model gets the idea of a budget was not seen; whether the line changes anything is what the second check and the batch test |
| On Sonnet, level 3 depends on the drafts | Lab 2, confirming batch, skill in use | Best three checked drafts: 15 of 18. Unpicked drafts: 17 of 20 on graphs and 0 of 20 on permutations (`results/confirm.jsonl`); inside the skill 3 of 12, and 0 of 4 where drafts were made, with rounding removed | Bound tasks only |
| The scored-task mechanisms hold on new tasks | Confirming batch | 416 calls, plan fixed beforehand (`confirm-plan.md`): beat the drafts 22 of 40 (Opus) and 17 of 40 (Sonnet) against 1 and 0 of 48 plain; keep going 13 of 40 on Opus against 1 of 40 for plain at high effort; all four tests pass after Holm correction | Three of the four rest on one of the two tasks |
| The installed skill does what its texts did, and starts when it should | Skill in use | 128 calls (`skilluse-plan.md`): level 3 on a bound task 8 of 12 against 1 of 12 (p = 0.009), 6 of 6 on Opus; level 2 on open requests 10% overlap against 56% with no skill and 25% with the one line, lower in 6 of 6 cells; started on 10 of 10 and 0 of 10 trigger prompts on each model | One old bound task; one call per trigger prompt and model; prompts written by the description's author |
| The default for a better answer is level 3, and level 2 on a scored task only when drafts cannot be had | Skill in use | Fourth text, 54 calls (`skillfrozen-plan.md`, "The retest as run"): level 3 named, original replies Opus 6 of 8, Sonnet 4 of 8 (all on `graphs`); no level named, drafts started in 5 of 11 calls (Opus 5 of 6, Sonnet 0 of 5). Level 2 on a scored task when drafts cannot be had was not run | 3 or 4 calls a cell; bars set by the author of the changes; no significance test |
| The effort advice, and a level or raised effort but not both | Third study and follow-up A | The effort advice follows the third study (Sonnet: `high` as good as the levels; Opus: `xhigh` refused on both construction calls tried; the one Sonnet `xhigh` call on a construction task, the `divchain` pricing call at about 183,000 output tokens, was refused too). The one-or-the-other rule follows follow-up A (beat the drafts at `high` not shown to add to `high`). **Not tested as installed:** the fourth retest set no effort | Not run in the retest |
| Effort is the largest lever | Lab 2 | Plain prompt at maximum effort: Opus 8 of 8, Sonnet 10 of 12, at $1.84 to $2.50 an Opus call | Lab 1 did not vary effort |
| Keep the long shot at 70% | Lab 2 | At 50% or 30%: 12 wrong claims of 141 and Opus 13 of 24 | — |
| A declined call is a limit | Lab 2 | Opus was declined in 7 of 11 improvement calls on constructions | No rewording was tried, and none should be |

## Where the labs agree

- **More plain samples do nothing.** Lab 1: the best of three plain answers moved Sonnet's open answers by +0.005 (interval -0.012 to +0.022). Lab 2: the best of five plain answers was original in 0% of draws on one task and at most 24% on the other.
- **Real earlier answers work as material.** Lab 2 shows them to be beaten; Lab 1 shows them to be excluded. Both moved answers further than any instruction about how to think.
- **Ask for the answer itself.** Lab 1 found the critic's commentary leaking into about a third of answers and added "the answer only". Lab 2 found that asking for a minimum length of reasoning led to declined calls.

## How the disagreement was settled

Lab 1 counted candidates and a critic as its best mechanism; Lab 2 counted it among those that did little. The reading was a difference of aim: Lab 1 asked whether the answer left the default, Lab 2 whether it beat every plain answer. Batch 19 and the cross-tests tested that reading from both sides, and it held:

- On Lab 2's open requests and on Lab 1's puzzles, where the aim is a different answer, the critic text is the best one-call text.
- On Lab 2's bound tasks, where the aim is a better answer, it gave nothing original in 24 answers.
- Keep going shows the reverse: strong on the bound tasks, weak on the puzzles and on the open requests.

## What changed after the cross-tests

- **Level choice for "different".** The draft said level 3 was the most reliable level for both aims. For a different answer, the one line (level 1) is now the default, candidates and a critic became level 2 after review round 3 (the user's decision, 9 December), and level 3 is for users who already have answers to beat, and for names.
- **Why beat the drafts works.** The draft said the comparison with the drafts does the work. On open requests, avoiding the drafts does as much on the overlap measure. The skill still asks to beat them, because the bare "differ" wording gave wrong answers on one-answer puzzles and reached known answers only.
- **Candidates and a critic on "better".** "Little" became "none".
- **Answers already given.** It was Lab 1's finding, tested only as a chain with written steps. Both chains in the skill's wording have now been tested on both labs' tasks.

## What is still untested

- **Quality and fit of open answers.** Every open-request result measures distance from plain replies, not whether the answer is good.
- **Longer open work:** essays, designs, strategies. Only short lists and short puzzle answers were tested.
- **Listing the plain default as already given**, so that it does not come back once the unusual answers are taken. Lab 1 saw the default return and proposed this without testing it. It is not in the skill.
- **Answers already given across independent runs** that cannot see each other in order. Every test was a chain.
- **Raised effort with the critic text.** Effort was varied only with the plain and keep-going prompts. "Think harder" is no longer a level: plain at high effort gained little on the bound tasks (3 of 12 and 3 of 24), and the evidence for effort there is at the highest settings. On the third study's tasks effort `high` gained a great deal (23 of 28 on Sonnet, 5 of 12 on Opus; below), so "gained little" holds for the bound tasks only.
- **The general keep-going text on a scored task: now tested (batch 21).** The keep-going text (now level 2) as worded: Opus 7 of 12, Sonnet 2 of 12 (1 with rounding removed). Level 4 as worded: Opus 10 of 11, Sonnet 8 of 12. Weaker on Opus than the wording that has the model say what each round gains (20 of 24).
- **Whether the critic's method does more than one line.** A bare "give unusual answers" instruction matched it on open requests (10% / 18% overlap against 18% / 14%) and nearly on the puzzles (35 of 40 beyond known against 39 of 40, p = 0.20), and did nothing on bounds (1 of 24) (batches 21a and 22). The critic is kept on the untested expectation that it is less fragile.
- **Rounding.** With every bound rounded down, Sonnet's keep going is 4 of 24 (published 9) and its checker loop 4 of 12 (published 7); Opus and beat the drafts do not change (`lab/robust.py`). The skill's table says "little on Sonnet" for that reason.
- **Thinking.** Sonnet answered the general texts on open requests with no thinking and at plain length, so the critic's effect there (69% to 18%) is the instruction's. A bare "be unusual" control, run later (batch 21a), did the same: 10% / 18%.

## A correction

An earlier summary said that in both labs, having the model name its own obvious answers and avoid them was weak. Lab 2 tested that on Opus and Sonnet (2 of 12 and 0 of 12). Lab 1's version ("list the 10 expected answers, then ban them") was run only on local open models, which do not count as evidence under the project's rules. The agreement is weaker than that summary stated.

## What changed after the frozen-skill batch (10 December 2026)

The skill was run as installed with its text frozen (230 calls, `skillfrozen-plan.md`), and six things in the text were changed afterwards. The sections above describe the text before these changes.

- **Default level on an open request: level 2,** where the one line (level 1) was the default. With no level named the skill ran level 2 in most calls anyway, and in the earlier run as installed level 2 left plain answers further behind than the one line (10% of items shared with plain replies against 25%).
- **Default level on a scored task: level 4,** where it was level 3. Of six planned tests only level 4 on Opus passed (6 of 8 original against 0 of 8 with no skill; level 3 gave 5 of 8).
- **The closing line's example names no level.** It named level 2. Whether that pulled calls toward level 2 was not measured.
- **Getting the drafts is step 1 of level 3, with the text to send.** Sonnet started no draft writer in 6 of 16 calls at levels 3 and 4.
- **The closing line may be left out on a strict format.** It was missing in 10 of 28 calls on requests that asked for items only.
- **More thinking comes first on a scored task.** No skill at effort `xhigh` gave 6 of 8 on Sonnet and 7 of 8 on Opus, as well as the best level or better.

The revised text was then run: a retest of 54 calls with four bars fixed in advance (`skillfrozen-plan.md`, "The retest"). One bar was met.

- **Held:** level 4 on Opus, asked for by name, gave original replies in 8 of 8 calls (14 of 16 over the two texts), with three draft writers given the request word for word in every call.
- **Did not:** with no level named the skill still ran level 2 on a scored task and started no draft writer (0 of 9 calls; 0 of 10 before the changes). Sonnet started its draft writers in 4 of 16 calls at levels 3 and 4 (8 of 16 before).
- **Fixed on Sonnet:** the closing line now reports the level that was run.
- **Eight more Sonnet calls at level 3 with no cost cap on the call** started the draft writers in 4 of 8, against 1 of 8 with the cap. The cap may explain part of the missing drafts; the difference is not told apart from chance at this size.

So the changes to the default levels and to the draft step did not do what they were made for. The instructions were left as they are. The text as shipped on 10 December differed from the retested one only where it reports these results, and in that form it was not run. It was replaced on 17 December by the fourth text, below.

**The fourth text and its retest (17 December 2026).** The text was changed in seven places (`skillfrozen-plan.md`): level 3 as the default for a better answer, level 2 on a scored task only when drafts cannot be had, the checker loop added to a level's work, new effort advice, a level and raised effort as one or the other, a declined level 4 call answered at level 3, and best-of-several plain answers no longer listed as useless. It was frozen (`97ae602f…`) and run as installed in 54 calls with five bars. Four were met. Bar 2 was not: with no level named, a draft writer started in 5 of 11 calls (Opus 5 of 6, Sonnet 0 of 5). At level 3, Sonnet fetched drafts in 8 of 8 calls and was original in 4 of 8, Opus in 6 of 8. Four of the seven changes were not tested: the effort advice, the one-or-the-other rule, the declined level 4 instruction, and the note that picking the best of several plain answers is no longer listed as useless. The sentence "In this form the text has not been run" in the shipped text is out of date, and so are other lines (47, 53, 133 and the effort advice at 107 to 109); `skillfrozen-plan.md` lists them, with the retest's figure for each. They were left unchanged on purpose, since any edit gives a text that has not been run.

## What the third study adds (16 December 2026)

As of 16 December the skill's text was unchanged and was not rerun. The study ran the mechanisms' prompt texts directly with `claude -p`, not the installed skill: plain, plain at effort `high`, keep going (level 2, Opus only), beat the drafts (level 3) and both (level 4). It used new kinds of task (points in a square, longest paths, boards, shortest derivations, worst inputs), 8 plain replies and 4 replies per other arm, task and model, every answer checked by a program. The plan is `study3-plan.md`, the results are in `decision-log.md` ("Third study, part (b)" and "part (c)") and `research.md` (Part 4).

**What it supports**

- **Beat the drafts is strong for "better".** On Sonnet, 19 of 28 original replies against 7 of 56 plain, over 7 tasks in 5 families (planned test, task as the unit, exact two-sided sign-flip p = 0.031). On Opus, 9 of 12 against 2 of 24 on 3 tasks, descriptive only. Level 4 was close: 20 of 28 on Sonnet, 8 of 12 on Opus.
- **Mechanisms did not give wrong answers.** None in the 84 replies of the three Sonnet arms. On Opus no answer that was given was wrong; refused calls count as wrong.
- **Beat the drafts is ahead of keeping the best of a few plain replies, modestly.** The figure is the chance that a reply beats the best of k plain replies (k from the tokens ratio, at most 7), where one half means "as good as sampling". Beat the drafts: 0.68 on each model. Level 4: 0.67 on Sonnet, 0.53 on Opus (level with sampling). Keep going on Opus: 0.32 (behind sampling on all three tasks). Effort `high`: 0.75 and 0.58. An earlier reading here, that more plain samples do not explain the gains for any arm, compared the figure with a plain reply's own and was withdrawn after review round 5.
- **A declined call is a limit.** On Opus 8 of the 36 calls of keep going, beat the drafts and level 4 were stopped by Claude's safety check (label "reasoning_extraction"), none of the 36 plain and effort `high` calls. None on `spread`. They were not run again. The stops go with long replies, so part of this may be length.
- **Keep going alone is the weaker route to a better answer.** On Opus 4 of 12, a third of its calls refused, against 9 of 12 for beat the drafts.

**What it qualifies**

- **On Sonnet, levels 3 and 4 are not shown to be better than raising the effort.** Plain at effort `high` gave 23 of 28 original replies at the same mean output tokens once drafts are counted (matched on average, not task by task). Beat the drafts minus effort `high`: original -0.14 (p = 0.63); level 4 minus effort `high`: -0.11 (p = 0.66). Seven tasks cannot tell these apart, so the reading is "no better than effort `high`", not "worse". A level together with effort `high` was not run in the batch (see the follow-ups below). This agrees with the frozen-skill runs, where no level was supported on Sonnet, and with the skill's advice to raise the effort first on a scored task. It does not agree with the skill's sentence that effort "high" alone gained little: on these tasks `high` was enough. The fourth text changed the effort advice (17 December); that advice was not run in its retest.
- **On Opus, whether levels 3 and 4 beat thinking longer is not answered.** They gave more original replies than effort `high` (9 and 8 of 12 against 5 of 12) but used about 2.2 and 1.8 times its output tokens, drafts counted, and cost $3.11 and $2.55 a reply against $1.38. Effort `high` was the only raised effort run on Opus in the batch (see the follow-ups below).
- **Beat the drafts did not hold on every task.** On `worst` it gave 0 of 4 on Sonnet: the replies were short and three of the four repeated a draft's values.
- **"Original" can be thin.** On `divchain`, Opus's plain replies already reach the best known on two of three cases, and every original reply is the same one step (77 against 76).

**Follow-up runs after scoring (16 and 17 December 2026).** Two small runs added after the third study was scored, planned before their calls (`study3-plan.md`). Code `lab/study3follow.py`, records `results/study3-follow.jsonl`, score `results/study3-follow-score.txt`.

- **Beat the drafts at effort `high` (Sonnet, 28 calls)** gave 23 of 28 original replies, the same as plain at effort `high`. The follow-up's one test (T3): mean difference 0.00, p = 1.00, interval -0.38 to 0.25. Not shown to add to effort `high`. Tokens with drafts counted 2.7 times; 5 of 28 calls refused by the safety check.
- **A plain request at effort `xhigh` (Opus)** was refused in both calls tried ($6.28) and stopped. The Opus comparison against thinking longer stays open.
- The skill's shipped text was unchanged at that point.

**Limits.** 4 replies a cell. Sonnet: 7 tasks and one planned test. Opus: 3 tasks in 2 families, one task dropped on cost, no test. The Sonnet task set was fixed after the pilot's plain replies were seen, by a rule written before them. "Original" is against the same model's own plain replies. The tasks are small constructions with a program as checker; open-ended work is not covered. One reference value (`spread`, n = 13) was wrong and was corrected after scoring; it touches only "gap closed" (see `research.md`, Part 4).
