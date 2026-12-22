# Every mechanism tested, and why the skill uses the ones it does

The first two studies tried about sixty mechanisms and variants. The skill uses five. This file lists all of them with their results on Claude models and what became of each. A third study tried no new mechanism: it ran three of the skill's levels and a plain request at effort `high` on new kinds of task ("Third study: four arms on new kinds of task", below). `research.md` tells the story; `mechanisms.md` has the exact texts of the ones that worked.

## Contents

- How the five were chosen
- First study: 24 mechanisms for leaving the default
- Second study: 36 arms for beating the default
- Arms run on open requests and in the cross-tests
- Third study: four arms on new kinds of task
- What the skill leaves out although it worked

## How the five were chosen

A mechanism went into the skill if it met all of these:

1. **It beat a control that spends the same.** In the first study the control is three plain answers with the model picking the best; in the second it is the plain prompt at higher effort and the best of five plain answers.
2. **It kept answers right.** Wrong answers were counted by a program for every arm.
3. **It worked on both Sonnet and Opus,** or the skill says on which one it does not.
4. **It says nothing about the task,** so the same text can be attached to any request.
5. **It survived the other study's test,** or the skill limits it to the aim it was tested for.

| In the skill | From | Why it is in |
|---|---|---|
| Beat the drafts | Second study | The most reliable arm for a better answer on both models, unchanged when rounding is removed, held up against answers it never saw, carried over to conditions and constructions, and also left the default on open requests and puzzles |
| Candidates and a critic, one call | First study | The best single call for a different answer in both studies' tests (19 or 20 of 20 beyond known answers; overlap 18% and 14%), with almost no wrong answers and no extra calls. Limited to that aim: 0 of 24 on scored tasks |
| Keep going with one licensed long shot | Second study | The best text with no setup on Opus (20 of 24). On Sonnet it is weak (4 of 24 with rounding removed), which the skill states |
| Checker's report, then keep going | Second study | No wrong claims in 72, and the widest reach of any arrangement on Opus |
| Answers already given | First study, confirmed in the second | The only thing in either study that made repeated runs differ (4.2 to 4.8 different answers per five, against 1.0 to 2.5), with the rule that lets a single right answer be repeated |

The third study (below) did not change this choice.

## First study: 24 mechanisms for leaving the default

Results are from the first puzzle round on Sonnet (29 puzzles, 10 answers per puzzle and mechanism): **valid / not the default / beyond known answers / different answers per ten**. Plain answers: 97% / 12% / 9% / 1.5. The round 4 variants were run on fewer puzzles and are described in words. Earlier results on local open models are in `first-study/framework.md` and are not used here.

| Mechanism | What it does | Sonnet | What became of it |
|---|---|---|---|
| `best_of_3` | Three plain answers; the model picks the most original | 99% / 16% / 10% / 1.4 | Control. Returns the default |
| `generator_critic` | Eight candidates, then a critic picks the least expected workable one | 82% / 34% / 31% / 2.5 | The base of everything kept. Its wrong answers came from the prompt's wording |
| `generator_critic_repair` | The same, then a check against the request and a rewrite | 96% / 38% / 34% / 2.6 | Worked, at 4 calls. Replaced by a check inside one call |
| `transfer_critic_repair` | Four candidates from four random fields, a critic, then repair | 97% / 37% / 30% / 2.6 | Worked, no better than the plain critic at twice the calls. Dropped |
| `parallel_cross` | Three answers from separate contexts, then a cross of two | 89% / 36% / 18% / 2.0 | Mostly lands on known answers. Dropped |
| `staged_constraints` | Wild answers first, then the wildest made workable | 87% / 30% / 22% / 2.4 | Dropped: weaker than the critic and less often valid |
| `exhaust_obvious` | List the ten expected answers, then ban them | 74% / 28% / 19% / 2.6 | Dropped: a quarter of answers wrong |
| `stress_rewrite` | Plain answer, where it would fail, then a rewrite | 88% / 36% / 11% / 2.1 | Dropped: lands on the second usual answer |
| `flaw_inversion` | Plain answer, its worst flaw, then a redesign around the flaw | 93% / 30% / 14% / 2.3 | Dropped: same pattern |
| `flaw_inversion_repair` | The same, then repair | 97% / 30% / 14% / 2.2 | Dropped: 5 calls for the same result |
| `remove_keystone` | Plain answer, then an answer without the element it leans on most | 83% / 25% / 4% / 1.6 | Dropped |
| `assumption_inversion` | Answer with one shared assumption made false | 49% / 8% / 9% / 1.8 | Dropped: half its answers wrong |
| `assumption_inversion_repair` | The same, then repair | 98% / 24% / 19% / 2.5 | Dropped: the repair restores validity and little else |
| `distant_transfer` | Borrow a mechanism from a random unrelated field | 97% / 12% / 8% / 1.5 | Dropped: no different from plain on puzzles |
| `constraint_repair` | `distant_transfer`, then repair | 98% / 16% / 12% / 1.5 | Dropped |
| `need_first_transfer` | The underlying need, how three unrelated settings met it, then an answer | 98% / 12% / 9% / 1.5 | Dropped: no different from plain |
| `critic_unnumbered` | The critic, with candidates shown without numbers and asked for the answer itself | Altered classics right 90%, from 40% | Kept: this fixed the wrong answers |
| `critic_checked` | The same, with the critic told to check each candidate first | No gain over `critic_unnumbered` | Dropped as a separate step; the check stayed in the final text |
| `critic_ban` | The critic, shown earlier answers and told to avoid them | More variety, altered classics right 18% (Haiku) | Dropped: a ban without a check gives wrong answers. The second study's exclusion-only arm later showed the same |
| `critic_ban_checked` | The same with the check, and "repeat a correct answer if all are taken" | Valid 96%, variety doubled | Kept: this is "answers already given" |
| `parallel_critic` | Three candidate lists from separate contexts, one critic | No gain at twice the calls (Haiku) | Dropped |
| `critic_one_prompt` | Both steps in one prompt | 165 of 165 valid; on Opus 55% beyond known | Kept and reworded: it landed on the famous alternative |
| `critic_one_prompt2` | Reworded: worked candidates, discard the failing and the famous, exclude answers already given | 96% / 58% / 17 of 20 (11 puzzles) | Kept. The skill's text is this one with the steps done before replying |
| `arbitrary_selector`, `transfer_then_critic` | Proposed by the model during the study | Not run on Claude | Not used |

## Second study: 36 arms for beating the default

Results are **original answers, Opus / Sonnet**, on the two bound tasks together, each scored against all 24 plain answers for its task and model. Where removing rounding changes a count, the second figure is given in brackets (see "Rounding" in `research.md`). Wrong claims are for both models together.

### Prompt text only

| Arm | What it asks | Original | Wrong claims | What became of it |
|---|---|---|---|---|
| Plain | Nothing added | 1 of 48 / 0 of 48 | 5 of 288 | Reference |
| Keep going with licensed long shot | Improve at least five times; one answer may be 70% likely | 20 of 24 / 9 of 24 (4) | 2 of 144 | **In the skill** |
| The same, paraphrased | | 8 of 12 / 3 of 12 (0) | 6 of 72 | Shows wording matters. The skill says to use the text in full |
| The same, two sentences | | 3 of 12 / 1 of 12 (0) | 4 of 69 | The same |
| The same at 50% | | 7 of 12 / 4 of 12 (1) | 6 of 69 | Kept at 70%: more wrong answers, fewer original |
| The same at 30% | | 6 of 12 / 5 of 12 (2) | 6 of 72 | The same |
| The same at low effort | | 0 of 12 / 8 of 24 (2) | 2 of 108 | Showed the text works through thinking |
| The same at high effort | Sonnet only | 4 of 6 (3) | 0 of 18 | Not a level of the skill any more: "high" effort alone gained little on these tasks (on the third study's tasks it gained a great deal, below), and the skill now says to raise effort as far as affordable at any level |
| Keep going alone | Improve at least five times | 9 of 24 / 3 of 24 (2) | 0 of 144 | Weaker than with the long shot |
| Licensed long shot alone | One answer may be 70% likely | 6 of 12 / 2 of 12 | 2 of 72 | Weaker than the two together |
| Keep going with a different-idea quota | Improve; each answer from a different idea | 11 of 12 / 4 of 11 (3) | 0 of 69 | Not in the skill: all right, but nothing the long-shot form did not find |
| Different-idea quota | Each answer from a different idea | 3 of 12 / 0 of 12 | 1 of 72 | Dropped |
| Weakest case first | Find where the usual answer fits worst and build from there | 6 of 12 / 0 of 12 | 0 of 72 | Dropped: Opus only |
| The brief's method in one paragraph | Eight candidates, discard, pick the least expected | 2 of 12 / 0 of 12 | 0 of 72 | Dropped for scored tasks |
| Candidates and a critic, final answer only | The first study's text | 0 of 12 / 0 of 12 | 2 of 144 with the next | **In the skill for open requests only** |
| Candidates and a critic, steps written | | 0 of 12 / 0 of 12 | | The same |
| Name the default and avoid it | | 2 of 12 / 0 of 12 | 1 of 72 | Dropped |
| Successor framing | "What replaced the usual answer?" | 0 of 12 / 0 of 12 | 0 of 72 | Dropped |
| Unexpected observations first | | 2 of 12 / 0 of 12 | 0 of 72 | Dropped |
| Overshoot and retreat | Claim too much, then pull back | 2 of 12 / 0 of 11 | 2 of 69 | Dropped |
| Unused givens | Use what the question gives and the usual answer ignores | 1 of 12 / 0 of 12 | 0 of 72 | Dropped |
| Six certain facts first | | 0 of 12 / 0 of 12 | 0 of 72 | Dropped: below plain |
| "Think outside the box" | | 1 of 6 / 0 of 6 | 0 of 36 | Dropped |
| Brainstorm twelve, then select | | 2 of 6 / 0 of 6 | 0 of 36 | Dropped |
| A principle or another field first | | 0 of 6 / 0 of 6 | 0 of 36 | Dropped |
| Verbalised sampling | List answers with how likely others are to give each | 0 of 6 / 0 of 6 | 0 of 36 | Dropped |
| "Write at least N words of reasoning", and a matched control | | Refused | | Refused by Claude's safety check on both models. Not reworded |

### Arrangements of calls

| Arm | What it does | Original | Wrong claims | What became of it |
|---|---|---|---|---|
| Beat the drafts | Show the three best plain answers and ask to beat them | 18 of 18 / 15 of 18 | 9 of 108 | **In the skill** |
| The same, scored against answers it never saw | | 12 of 12 / 10 of 12 (9) | 5 of 72 | The check that it is not an artefact |
| The same, "on as many objects as possible" | | 12 of 12 / 11 of 12 | 3 of 72 | Not in the skill: the wording only fits tasks with many cases. In `mechanisms.md` as a variant |
| The same, with keep going | | 12 of 12 / 10 of 10 | 1 of 66 | The skill's level 4: three times the cost on Opus, no further reach, fewer wrong claims on Sonnet |
| The same, with the long-shot allowance only | | 7 of 7 / 9 of 12 | 10 of 57 | Dropped: more wrong claims |
| The same, a second round | Show the best of plain and round 1 | 10 of 10 / 11 of 12 | 7 of 66 | Not in the skill: no reliable gain at $1 a call |
| Checker's report, then keep going | A program's report on the first answer, then improve | 12 of 12 / 7 of 12 (4) | 0 of 72 | **In the skill** |
| Checker's report alone | | 11 of 12 / 3 of 12 (2) | 0 of 72 | Reliable but tunes small details. The skill adds keep going |
| Disagreement mining | Show two earlier answers; build from where they differ | 4 of 6 / 2 of 6 (0) | 5 of 36 | Dropped: beat the drafts does more with fewer wrong claims |
| Show and forbid | Show the model its own answer; require a different idea | 3 of 6 / 2 of 6 | 2 of 36 | Dropped |
| Blind relay | A second call improves an "angle" without the history | 1 of 12 / 1 of 12 | 0 of 72 | Dropped |

### Controls

| Control | Original | Note |
|---|---|---|
| Plain at high effort | 3 of 12 / 3 of 24 | About what the mechanisms cost |
| Plain at maximum effort | 8 of 8 / 10 of 12 | The yardstick. 4 more Opus calls did not complete, 2 of them refused. $1.84 to $2.50 an Opus call |
| Best of five plain answers | at most 24% of draws / 0% | Drawn offline from the plain answers |

## Arms run on open requests and in the cross-tests

Figures are Sonnet / Opus. Overlap is the share of a reply's items also found in plain replies it never saw (lower is further from the default). Puzzles are the first study's eleven.

| Arm | Open requests: overlap | Puzzles: right, and beyond known | What became of it |
|---|---|---|---|
| Plain | 69% / 78% | 100% / 100%; 0 of 40 / 0 of 39 | Reference |
| Candidates and a critic, final answer only | 18% / 14% | 100% / 98%; 20 / 19 of 20 | **In the skill:** level 2 for open requests |
| The same, steps written out | 6% / 10% | not run | Not in the skill: five times the cost, and written-out reasoning risks a refusal |
| Beat the drafts | 6% / 14% | 98% / 100%; 14 / 13 of 20 | **In the skill:** level 3 |
| Keep going (general text) | 51% / 63% | 100% / 96%; 2 / 4 of 20 | In the skill for scored tasks only |
| Differ from the drafts only | 8% / 18% | 82% / 85%; 5 / 1 of 20 | Dropped: 18 wrong of 40 where one answer is right. The skill says "beat, never only differ" |
| One line: "Give unusual answers that most people would not think of." | 10% / 18% | 96% / 100%; 17 / 18 of 20 | **In the skill:** level 1 for open requests, since review round 3. Matched the critic for a different answer; on bound tasks 1 original answer in 24, so it does nothing for a better one |
| Beat the drafts, separate drafts for each reply | 11% / 14% | not run | Confirms the row above was not an artefact of shared drafts; replies repeat less (12% / 24% of items against 37% / 48%) |
| Critic with answers already given | 4% / 5% | 100% / 96%; 15 / 18 of 20 | **In the skill** |
| Beat the drafts with answers already given | 3% / 2% | 98% / 100%; 15 / 13 of 20 | **In the skill** |
| The first study's chained critic, steps written | not run | 96% / 93%; 17 / 16 of 20 | Replaced by the two rows above at half the cost |

## Third study: four arms on new kinds of task

Original replies on tasks neither earlier study used, checked by program (`research.md`, Part 4). Sonnet: 7 tasks, 4 replies an arm and task (8 plain). Opus: 3 tasks, descriptive only. Plain gave 7 of 56 on Sonnet and 2 of 24 on Opus.

| Arm | Sonnet | Opus | What it means for the skill |
|---|---|---|---|
| Plain at effort `high` | 23 of 28 | 5 of 12 | The yardstick. On Sonnet it did as well as or better than the two draft-showing levels at the same mean output tokens. The skill's earlier sentence that effort "high" alone gained little did not hold on these tasks; the skill's present text (fourth text, about line 104) now says so itself: `high` gained a lot on the new tasks and little only on the two bound tasks |
| Keep going (level 2), Opus only | not run | 4 of 12 | The weakest arm: a third of its Opus calls were refused, and it was behind keeping the best of a few plain replies. Agrees with the skill's advice to use the levels with drafts, not level 2, when the aim is a better answer |
| Beat the drafts (level 3) | 19 of 28 | 9 of 12 | More original replies than plain on new kinds of task on both models (a planned test on Sonnet; 0 of 4 on one task, `worst`; descriptive on Opus). On Sonnet, not shown to be better than effort `high`; on Opus, ahead of it at about 2.2 times the tokens, and the one arm clearly ahead of keeping the best of a few plain replies. Read from the records after the fact, the better of two plain replies at effort `high` did about as well for about the same tokens (13 of 18 pairs against 9 of 12 and 8 of 12), so at equal tokens this is not shown. |
| Both (level 4) | 20 of 28 | 8 of 12 | Much the same as level 3. On Opus, 3 of its 12 calls were refused, and it was level with keeping the best of a few plain replies |
| Beat the drafts at effort `high` (follow-up run after scoring, 16 and 17 December) | 23 of 28 | not run | Same as plain at effort `high` (23 of 28). T3, a planned follow-up: mean difference 0.00, p = 1.00, interval -0.38 to 0.25; not shown to add to effort `high`. Gap closed 0.61 against 0.50. 5 of 28 calls refused by the safety check after 280,000 to 476,000 output tokens (plain at effort `high` had none). Tokens with drafts counted 161,000 a call against 60,000 (2.7 times); $1.64 a call against $0.60; $39.82 recorded |
| Plain at effort `xhigh` (follow-up run after scoring) | not run | 2 calls tried, both refused | Planned as 12 calls, stopped after its 2 price-check calls (143,000 and 166,000 output tokens, $6.28). Nothing scored. The Opus comparison against thinking longer stays open |

No new mechanism was tried. The study retested the skill's levels 2, 3 and 4 against a plain request and a plain request at raised effort, on twelve candidate tasks of which seven (Sonnet) and three (Opus) could be used. On Sonnet, beat the drafts against plain was the one planned test and was confirmed (19 of 28 against 7 of 56, p = 0.031). On Opus there is no plain arm at matched tokens, so the study does not say whether levels 3 and 4 beat thinking longer. One such arm (plain at effort `xhigh`) was tried in a follow-up run after scoring and was refused in both calls tried. Read from the records after the fact, the better of two plain replies at effort `high` did about as well for about the same tokens (13 of 18 pairs against 9 of 12 and 8 of 12), so at equal tokens this is not shown.

**The skill's fourth text, run as installed (17 December 2026).** Not a new mechanism. 54 calls, $37.38, five bars fixed in advance (`skillfrozen-plan.md`). Four were met. Bar 2 was not: with no level named, a draft writer was started in 5 of 11 bound-task calls where the skill ran (Opus 5 of 6, Sonnet 0 of 5). Level 3 named: Sonnet fetched drafts in 8 of 8 calls but was original in 4 of 8 (all on one task), Opus original in 6 of 8. Level 4 on Opus: 7 of 8. Four of the seven changes were not tested: the effort advice, the one-or-the-other rule for a level and raised effort, the declined level 4 instruction, and the note that picking the best of several plain answers is no longer listed as useless.

**The third study repeated on an OpenAI model (21 December 2026).** Not a new mechanism. On gpt-6.2-astra, seven tasks, beat the drafts (level 3's text used as a prompt, not the installed skill) gave 26 of 28 original replies against 5 of 56 for a plain request. That was the one planned test and it was confirmed (p = 0.016). A plain request at effort `high` gave 28 of 28 at about 1.3 times the tokens. That arm was chosen after the batch was scored, and the two are not shown to differ (p = 0.50). Levels 2 and 4 and the installed skill were not run there (`research.md`, Part 5).

## What the skill leaves out although it worked

- **"As many objects as possible"** (beat the drafts, Opus): the typical answer reached 12 times as far on one task. It only makes sense where an answer is scored on many cases.
- **Keep going with a different-idea quota:** as original as the long-shot form on Opus with no wrong claims, but its answers were ones other arms had already found.
- **The critic with its steps written out:** a little further from the default and more varied between runs, at five times the cost.
- **Maximum effort with no text at all:** the strongest single lever in the second study. The skill says so and cannot set it from inside a conversation.
