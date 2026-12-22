# The research

Two studies asked the same question: how can a strong language model be made to give a more original answer without giving a wrong or useless one? The first study ended by writing a brief for the second. The second then tested the first's best method on its own bench, found that it failed there, and worked out why. This file gives each study's setup, what it learned, what it changed because of that, and its results, and then how the two were combined into the skill. A third study then ran the mechanisms on new kinds of task, with the task as the unit (Part 4). The skill's text was then changed and its fourth frozen text run as installed in 54 calls ("A second revision, and its retest"). Last, on 21 December 2026, the third study was repeated on an OpenAI model (Part 5).

All three studies used Claude Sonnet 5.5 and Opus 5.5 through `claude -p` on a subscription. Part 5 used OpenAI's gpt-6.2-astra through the Codex command line on a ChatGPT subscription. Whether an answer is right was decided by programs, never by a model's opinion. Whether an original answer is also a good one was not measured (see Limits).

## Contents

- Part 1: leaving the default (first study)
- Part 2: beating the default (second study)
- Part 3: the two together
- Part 4: new kinds of task, with the task as the unit (third study)
- Part 5: the third study repeated on an OpenAI model
- The skill, tested (including the fourth text's retest)
- Read from the records after review round 6 (no new calls)
- What the reviews asked for, and what was done
- Related work
- Limits
- Where the records are

## Part 1: leaving the default (first study, 24 November to 3 December 2026)

**Setup.** Sixteen mechanisms, and eight variants added later, were laid out on a grid: the failure each one counters (the pull to the most likely answer, anchoring, unchallenged assumptions and so on) against the point where it acts (input, generation, selection, iteration). Each was compared with a plain call and with a control that spends the same calls on plain answers and picks the best. All 24 are listed in `all-mechanisms.md`.

**What it learned, and what it changed**

| Learned | Changed |
|---|---|
| On open tasks the measures could not separate answers. Novelty alone rewarded word salad, and the judge model rated clichés above unusual answers and sat at its ceiling on Sonnet's answers. | Moved to puzzles where a program decides whether an answer is right and the known answers can be listed. Dropped local open models; their rounds are not used as evidence here. |
| Spending more calls on plain answers and picking the best returns the default: the same word 10 times of 10. | Kept as the matched-budget control in every later run. |
| What moves a strong model is listing candidates in one reply and choosing away from the obvious one. On Sonnet's retrieval puzzles it took non-default answers from 14% to 92%. Analogy and "criticise, then rewrite" did not. | Built every later mechanism on candidates and a critic. |
| The critic's wrong answers came mostly from the prompt's wording. Asked for "only the number" from a numbered list, it often chose correctly and replied with the list position. | Reworded the prompt, and corrected the earlier finding that "choosing the least expected answer breaks puzzles with one right answer". Valid answers on those puzzles rose from 40% to 90% (Sonnet) and from 55% to 90% (Opus). |
| A new default replaces the old one: Sonnet gave "caesious" 9 times of 10. | Showed each run the answers already given, with a check and a rule to repeat a correct answer when every correct one is taken. Different answers per five roughly doubled at the same validity. |
| Put into one prompt, the method made no mistakes (165 of 165 valid) but landed on the famous alternative: on Opus only 55% of answers were beyond the known list, against 95% for two calls. | Reworded: candidates must be worked answers, and the critic discards the famous as well as the failing. Beyond known rose to 80%. |

**Results.** Eleven puzzles (words with given letters, numbers with given properties, placements on a grid, and four classics altered so the famous answer is wrong). Five answers per puzzle and model for the critic, ten for plain. Figures are Sonnet / Opus.

| | Valid | Valid and not the default | Beyond the known answers (4 puzzles) | Different answers per five (words and numbers, placements) |
|---|---|---|---|---|
| Plain prompt | 100% / 100% | 8% / 5% | 0 of 40 / 0 of 39 | 1.8 and 1.3 / 1.0 and 1.0 |
| Final one-prompt critic, with answers already given | 96% / 93% | 58% / 55% | 17 of 20 / 16 of 20 | 4.2 and 4.7 / 3.8 and 5.0 |

- "Not the default" cannot exceed 64%, because four puzzles have one right answer.
- "Beyond the known answers" is measured against lists of 2 to 6 answers per puzzle, written by Claude. An answer off the list can still be a word many people know.

**Limits.** Five answers per cell. The last rewording changed three things at once. Open tasks were run only on Sonnet, with a judge that could not tell the answers apart.

**What it handed on.** The method was written as a brief for a fresh session: list eight worked candidates, discard those that fail a requirement or are familiar, choose the least expected one that could work, and check it by something other than recall. The brief gave no account of this study, so that the next one would choose its own path.

## Part 2: beating the default (second study, 3 to 8 December 2026)

**Setup.** The brief's method was used for every project-shaping decision (13 in all, each logged). The bench asks for claims a program can test on every case: upper bounds on the number of divisors of each integer from 2 to 20,000, and on the number of best moves in 627 tic-tac-toe positions. An answer is **original** if it is right on every case and tighter than every plain answer (a pool of 24) on at least one case. This is the test the conjecture program Graffiti used on itself. Later tasks added conditions, sets of numbers with no three in arithmetic progression, and open requests. Thirty-six arms were run on the bound tasks; all are listed in `all-mechanisms.md`.

**What it learned, and what it changed**

| Learned | Changed |
|---|---|
| The check in the method overturned the first choice of bench: recall said it was new, and a lookup found it already published. | Added a lookup outside the candidate's own field to every decision. |
| One-call instructions to think differently did little: "think outside the box" 1 of 6 (Opus) and 0 of 6 (Sonnet); brainstorm and select 2 of 6 and 0 of 6; the brief's own method in one paragraph 2 of 12 and 0 of 12. | Turned to mechanisms that give the model something to work on, or make it work in rounds. |
| "Keep going with one licensed long shot" worked on Opus (20 of 24). It works mostly by drawing more thinking: on Opus the text did nothing at low effort. | Added effort and best-of-five controls. The plain prompt at maximum effort became the yardstick: Opus 8 of 8 completed calls, with 4 more that did not complete (2 of them refused), at $1.84 to $2.50 a call. |
| The method's critic was discarding strong candidates for being familiar (the user's review, 7 December). | Familiarity became a label. The next screen found the strongest mechanism, showing three plain answers and asking to beat them. |
| That mechanism could have been an artefact of seeing the pool it was scored against. | Scored it against plain answers it never saw: 22 of 24 original, against 4 of 48 for plain answers scored the same way. |
| On long improvement work, Opus was refused by Claude's safety check in 7 of 11 calls on one task. Requests for a minimum length of reasoning were refused on both models. | Treated refusals as a limit and tried no rewording. The general texts ask for the final answer only. |
| Five simulated reviewers (mean 5.4 of 10 for the research) said the open-request result was close to built in: "beat these" might only mean "avoid these". | Ran an exclusion-only control and counted request-and-model cells, not replies, in the tests (Part 3). |
| A reviewer found that much of Sonnet's result for keep going was rounding (below). | Every Sonnet figure is now given with rounding removed. The skill sends smaller models to the drafts for scored tasks. |

**Results on the bound tasks** (original answers; each wrong claim counted)

| Mechanism | Opus | Sonnet | Sonnet, rounding removed | Wrong claims |
|---|---|---|---|---|
| Plain prompt | 1 of 48 | 0 of 48 | 0 of 48 | 5 of 288 |
| Beat the drafts | 18 of 18 | 15 of 18 | 15 of 18 | 9 of 108 |
| Keep going with one licensed long shot | 20 of 24 | 9 of 24 | **4 of 24** | 2 of 144 |
| Checker's report, then keep going | 12 of 12 | 7 of 12 | **4 of 12** | 0 of 72 |
| Plain prompt at high effort (control) | 3 of 12 | 3 of 24 | 3 of 24 | 3 of 108 |
| Best of five plain answers (control) | at most 24% of draws | 0% | — | — |

- **Rounding.** The quantities are whole numbers, so a bound of 3.7 says the same as a bound of 3. Sonnet often "beat" the plain answers only by rounding one of them down. Scoring every bound rounded down removes this (`lab/robust.py`). Opus's results and beat the drafts do not change. Sonnet's keep going falls to 4 of 24, about what the plain prompt gives at high effort, and the held-out figure above falls from 22 to 21 of 24.
- **What holds on both models** is beat the drafts. Keep going and the checker loop are Opus results.
- **Carry-over.** Beat the drafts carried over to conditions (Opus 11 of 13, Sonnet 11 of 14) and to constructions (Opus 4 of 6 calls, with the other 2 refused; Sonnet 5 of 6). Keep going did not carry over to constructions on Sonnet.
- **Compute.** The mechanisms make Opus write far more: a median of 18,000 to 19,000 output tokens for beat the drafts on tic-tac-toe, against 2,000 for plain. Best of five and plain at high effort are the only controls for that, and neither matches the tokens.
- **Size.** "Original" counts any improvement somewhere. Typical answers beat the plain ones on about 100 of 20,000 integers.

## Part 3: the two together (8 December 2026)

The studies disagreed. Candidates and a critic was the first study's best method and one of the second study's failures. The reading was that the studies had different aims: the first asked for a **different** answer (not the default), the second for a **better** one (beats the default on a score). Each study's texts were then run on the other's tasks: 474 calls on five open requests answered as short lists, and 708 calls on the first study's puzzles and the second study's bound tasks. Figures are Sonnet / Opus.

| Text | Open requests: items also in unseen plain replies | Puzzles: right | Puzzles: beyond known | Puzzles: different answers per five | Bound tasks: original |
|---|---|---|---|---|---|
| Plain prompt | 69% / 78% | 100% / 100% | 0 of 40 / 0 of 39 | 1.8 / 1.0 | 0 of 48 / 1 of 48 |
| Candidates and a critic, one call, final answer only | 18% / 14% | 100% / 98% | 20 / 19 of 20 | 1.8 / 2.5 | 0 of 12 / 0 of 12 |
| Beat the drafts | 6% / 14% | 98% / 100% | 14 / 13 of 20 | 2.5 / 1.5 | 15 of 18 / 18 of 18 |
| Keep going with one licensed long shot | 51% / 63% | 100% / 96% | 2 / 4 of 20 | 2.2 / 1.2 | 4 of 24 / 20 of 24 |
| Either of the first two, with answers already given | 2% to 5% | 96% to 100% | 13 to 18 of 20 | 4.2 to 4.8 | not run |
| Differ from the drafts only | 8% / 18% | 82% / 85% | 5 / 1 of 20 | 1.2 / 1.8 | not run |

The keep-going row joins two wordings. On the bound tasks the text asks the model to say what each improvement gains; elsewhere it is the skill's general form, which asks for the final answer only. The general form was run on the bound tasks afterwards (see the controls below). Sonnet's bound-task figure is the one with rounding removed.

- **The reading held from both sides.** The critic is the best single call for a different answer and does nothing for a better one. Keep going is the reverse, on Opus. Beat the drafts serves both.
- **One call can be enough for a different answer.** The critic was further from the plain replies than keep going in all 10 request-and-model cells (two-sided sign test, p = 0.002; the cells are five requests on two models). No difference from beat the drafts was detected: the critic was further in 3 cells and nearer in 6 (p = 0.51). On names it fell short (50% and 37%, against 0% for beat the drafts).
- **On Sonnet this is the instruction alone.** In every Sonnet call on open requests the model used no thinking and replied in about 120 tokens, as for a plain prompt. No eight candidates were written anywhere. The instruction still moved its answers from 69% to 18%. Opus wrote about 500 tokens with the same text. A one-line instruction with no method did the same (see the controls below), so on open requests the listing step is not shown to add anything.
- **Single runs repeat each other.** With the answers already given listed, no item was repeated between replies, which is what the list asks for. On the puzzles this matched the first study's chained critic at half its cost.
- **The reviewers were partly right about avoidance.** On open requests, "differ from these" moved replies as far as "beat these" (further in 4 cells, nearer in 5). But on the four puzzles with one right answer it gave 18 wrong answers of 40, against at most 1 of 40 for the texts that let a correct answer stand. The skill asks to beat, never only to differ.
- **The overlap measure counts shared words.** Two items match when they share half their content words. Under exact matching plain replies overlap 43% / 61% and the arms keep their order. The measure rewards any departure from the plain replies, good or bad. The first study dropped a measure of this kind for that reason.

The skill follows this table, with one change made after the controls below: the one line first and then candidates and a critic for an open request, beat the drafts or keep going for a scored task, and answers already given whenever answers must not repeat.

### Controls added after the second review (9 December 2026)

Three controls the reviewers asked for, 362 calls, all scored by program (`results/batch21a.jsonl`, `batch21.jsonl`, `batch22a.jsonl`, `batch22.jsonl`). Figures are Sonnet / Opus.

| | Open requests: overlap with plain replies | Puzzles: right | Puzzles: beyond the known answers | Bound tasks: original answers |
|---|---|---|---|---|
| Plain prompt | 69% / 78% | 100% / 100% | 0 of 40 / 0 of 39 | 0 of 48 / 1 of 48 |
| Candidates and a critic | 18% / 14% | 100% / 98% | 20 / 19 of 20 | 0 of 12 / 0 of 12 |
| One line: "Give unusual answers that most people would not think of." | 10% / 18% | 96% / 100% | 17 / 18 of 20 | 0 of 12 / 1 of 12 |
| Beat the drafts, a separate set of drafts for each reply | 11% / 14% | not run | not run | not run |
| The skill's keep-going text for scored tasks (level 2), as worded | not applicable | not run | not run | 2 of 12 (1 with rounding removed) / 7 of 12 |
| The skill's level 4 text, as worded | not applicable | not run | not run | 8 of 12 / 10 of 11 |

- **One line does as much as the critic for a different answer, as far as this can measure.** On open requests the critic was further from plain replies in 4 cells and nearer in 5. On the puzzles the critic is slightly ahead on the four with a known list (39 of 40 against 35 of 40, Fisher two-sided p = 0.20) and level on the share of answers that leave the default (63% against 62%). The one line cost about two thirds of the critic's output.
- **One line does nothing for a better answer.** On the bound tasks it gave 1 original answer in 24, as "think outside the box" did earlier (1 of 12). The mechanisms for scored tasks are not replaceable by an instruction.
- **Start with the one line, then compare.** For a different answer, the cheapest thing to try is to add "Give unusual answers that most people would not think of." to the prompt. Then run the same request with the skill and keep whichever works better for the request at hand. The two measured alike here, on five open requests and eleven puzzles, and which one a person prefers is theirs to judge.
- **The skill makes the one line level 1 and keeps the critic as level 2.** This followed the third review round. Keeping the critic is a judgement: the critic's method (worked candidates, discard the failing and the familiar) is expected to be less fragile than a bare instruction across requests and models. That expectation was not tested.
- **The skill's own wordings work on scored tasks.** The keep-going text, with the final answer only, is weaker on Opus than the wording that has the model say what each round gains (7 of 12 against 20 of 24). On Sonnet only the texts with drafts hold: level 4 gave 8 of 12, the same with rounding removed. Wrong claims: 2 of 138.
- **Shared drafts were not the cause of the beat-the-drafts result.** With its own three drafts each reply moved as far, and replies repeated each other less (12% / 24% of items, against 37% / 48% with shared drafts). That comparison is three replies per cell against six, which overstates the gap.
- **Stated limits are mostly kept, with a small cost on Sonnet.** Each open request states a number of items and a word limit, which a program can check (`lab/openfit.py`). Plain replies kept both in 180 of 180. With the one line, the critic or beat the drafts, Sonnet broke the word limit in 10% to 13% of replies (3 or 2 of 30 or 15); Opus kept the limits in all but 1 of 105. Limits a program cannot read, such as a price limit, were not checked.
- **A partial answer on compute, from the existing runs.** No arm was run to match tokens, but the plain prompt was run at three effort levels. On Opus, plain at high effort used a median 3,400 output tokens and gave 3 of 12; the skill's keep-going text used 3,900 and gave 7 of 12 (not a significant difference); the tested keep-going wording used 6,900 and gave 20 of 24; beat the drafts used 10,100 and gave 18 of 18; plain at maximum effort used 98,000 and gave 8 of 8. On Sonnet, plain at high effort used 2,000 and gave 3 of 24; beat the drafts used 4,400 and gave 15 of 18; plain at maximum effort used 24,800 and gave 10 of 12. So beat the drafts reaches what maximum effort reaches at a tenth to a fifth of the output, not counting its three short draft calls. Whether keep going on Opus adds anything beyond the tokens it draws is still open: no plain run sits between 3,400 and 98,000 tokens.
- **Quality on open requests is left to the person asking.** A panel of the two models judged 110 blind pairs (`results/batch21c.jsonl`), and a blind rating by the user was prepared. Both were set aside, the panel after its figures had been seen: which list of names is better is a matter of taste, and the first study had already found a judge model could not settle it. The panel's figures are not used anywhere in this account.

### A confirming batch on new tasks (9 December 2026)

Every result above came from tasks that were also used to choose the mechanisms. This batch ran the mechanisms for scored tasks on two tasks they had never seen, with the arms, the sizes, the scoring and the four tests written down before the first call (`confirm-plan.md`) and not changed afterwards. 416 calls, all usable, none refused, $27.99 (`results/confirm.jsonl`, `lab/confirm.py`).

- **The tasks.** An upper bound on the longest increasing run of a permutation, checked on all 5,912 permutations of up to 7 items. An upper bound on the largest set of unconnected vertices of a graph, checked on all 27,474 connected graphs with 3 to 6 vertices.
- **The arms.** Plain prompt (24 replies per task and model), and 20 replies each of the one line, plain at high effort, keep going with one licensed long shot, and beat the drafts.
- **The drafts were not picked.** Each beat-the-drafts reply was shown three plain replies taken in rotation, as their claim lines only, right or wrong. In the earlier batches the drafts were the three best verified ones.
- **The count.** Original replies with rounding removed. Plain replies are scored against the other 23.

| | Sonnet, permutations | Sonnet, graphs | Opus, permutations | Opus, graphs |
|---|---|---|---|---|
| Plain prompt | 0 of 24 | 0 of 24 | 0 of 24 | 1 of 24 |
| One line | 0 of 20 | 2 of 20 | 0 of 20 | 0 of 20 |
| Plain prompt at high effort | 0 of 20 | 4 of 20 | 0 of 20 | 1 of 20 |
| Keep going with one licensed long shot | 2 of 20 | 4 of 20 | 0 of 20 | 13 of 20 |
| Beat the drafts | 0 of 20 | 17 of 20 | 4 of 20 | 18 of 20 |

The four tests (Fisher's exact, two-sided, the two tasks pooled, corrected together by Holm's method):

| Claim | Count | Difference (95% interval) | Corrected p |
|---|---|---|---|
| Keep going beats plain on Opus | 13 of 40 against 1 of 48 | 30 points (15 to 46) | 0.0003 |
| Beat the drafts beats plain on Opus | 22 of 40 against 1 of 48 | 53 points (35 to 67) | 0.00000003 |
| Beat the drafts beats plain on Sonnet | 17 of 40 against 0 of 48 | 42 points (27 to 58) | 0.0000004 |
| Keep going beats plain at high effort on Opus | 13 of 40 against 1 of 40 | 30 points (14 to 46) | 0.0007 |

- **All four are confirmed in the pooled count, and three of them by one task alone.** On permutations, keep going on Opus and beat the drafts on Sonnet gave no original reply. Only beat the drafts on Opus worked on both tasks (4 of 20 and 18 of 20). No claim went the other way on either task.
- **Why permutations gave so little.** The plain replies already hold the three bounds a textbook gives and their minimum. Sonnet's beat-the-drafts replies joined the drafts' bounds with a minimum, which equals what the plain replies already reach. Opus's four original replies each built a new square-root term from two quantities, tighter on 17 to 25 permutations.
- **What the originals were on graphs.** Sonnet's all rest on two bounds its plain replies never give, one from the number of edges (tighter on 1,440 graphs) and one from the smallest degree (180 graphs). Beat the drafts did not find a bound the other arms never reach; it reached the edge bound in 14 of 20 replies, against 4 of 20 for plain at high effort. Opus's plain replies already hold that bound, and its originals add a correction for triangles (tighter on 6,890 graphs) or a term for leaves (1,080 graphs); replies with both reach 9,755.
- **Two predictions made without a test held.** The one line gave 2 of 40 on Sonnet and 0 of 40 on Opus (predicted: at most 4). Keep going on Sonnet gave 6 of 40 (predicted: fewer than half).
- **Keep going on Opus follows its length.** Its median reply was 6,636 output tokens on graphs, where it worked, and 3,374 on permutations, where it did not. Plain at high effort wrote 3,284 and 2,673. This fits the earlier pattern, where its short replies were seldom original, and it was not a planned test.
- **Claims not counted as true,** out of 120 per arm and model (144 for plain): Sonnet plain 0, beat the drafts 7 (6 unreadable, 1 over the size limit, none false). Opus plain 3, keep going 11 (6 missing, 3 over the size limit, 2 false), beat the drafts 8 (6 over the size limit, 2 false).
- **Cost.** Beat the drafts on Opus cost $0.25 a reply on permutations and $0.18 on graphs, and keep going $0.09 and $0.16, against $0.05 to $0.06 for a plain reply. Every Sonnet arm cost under $0.06 a reply.
- **Limits.** Two tasks, both upper bounds in a fixed vocabulary, like the tasks the mechanisms were chosen on. 20 replies per arm, task and model. "Original" is against the same model's 24 plain replies.

## Part 4: new kinds of task, with the task as the unit (third study, 10 to 16 December 2026)

Review round 4 asked for three things that the first two studies could not give: more tasks of other kinds, with the task and not the reply as the unit of analysis; a plain arm matched for compute; and a graded measure of how much better an answer is, in place of only a yes-or-no one. The third study was run to answer them. It ran the mechanisms' prompt texts directly with `claude -p`, not the installed skill. Figures are Sonnet / Opus where both are given.

**Setup.**

- **The tasks.** Twelve candidate tasks in six families (sets of numbers, graphs and boards, shortest derivations, worst inputs, points in a square, longest paths), each with three cases and a program that checks an answer, written before any call (`study3-plan.md`).
- **The pilot.** Plain replies only, to keep tasks where plain replies leave room below the best known. 3 of 12 passed, where 8 were needed (4 once two outstanding calls on one task had replied). Plain replies already reached the best known on most of the others. By the plan's own rule the batch could not run as planned, and on 15 December the plan was amended: a Sonnet study on the 7 tasks where Sonnet's plain replies leave room, and a described Opus batch on 4 tasks.
- **One test, fixed in advance (T2).** Beat the drafts against plain on Sonnet, share of original replies, the task as the unit, by the exact two-sided sign-flip test over the 7 tasks.
- **Three measures.** **Original:** on at least one case, a right answer strictly better than every plain reply's right answer for that case. Unlike the earlier studies' rule, a reply need not be right on every case. One reply in the study is original with a wrong case, a Sonnet plain reply on `snake`; with the earlier rule plain on Sonnet would be 6 of 56 and no other count would change. **Gap closed:** the share of the gap between the best plain answer and the best known that a reply closes. **Beats a plain reply:** the chance that a reply's answer beats a randomly chosen plain reply's, ties counted half.
- **Two controls.** More thinking: the same plain request at effort `high`, compared at output tokens with the three drafts counted. Plain and the mechanisms ran at the command line's default effort (no effort was set), and no mechanism was run at effort `high` in the batch. One was in a follow-up run after scoring (see "Follow-up runs after scoring", below). More sampling: the arm's reply against the best of k plain replies, with k set from the tokens ratio.
- **Sizes.** 8 plain replies and 4 replies per other arm, per task and model. Every answer was checked by a program. No model's or person's opinion of an answer was used.

### Results on Sonnet (15 December 2026)

140 calls, $39.60, 7 tasks in 5 families. No call was refused or failed; 5 calls (3 at effort `high`, 1 beat the drafts, 1 level 4) logged one stop by the safety check and went on to reply. Original replies:

| Task (family) | Plain | Effort `high` | Beat the drafts | Level 4 |
|---|---|---|---|---|
| `queens` (B, boards) | 1 of 8 | 2 of 4 | 4 of 4 | 4 of 4 |
| `addchain` (C, shortest derivations) | 0 of 8 | 4 of 4 | 4 of 4 | 2 of 4 |
| `worst` (D, worst inputs) | 0 of 8 | 4 of 4 | 0 of 4 | 2 of 4 |
| `spread` (E, points in a square) | 1 of 8 | 4 of 4 | 3 of 4 | 2 of 4 |
| `heilbronn` (E) | 2 of 8 | 4 of 4 | 2 of 4 | 3 of 4 |
| `snake` (F, longest paths) | 2 of 8 | 2 of 4 | 4 of 4 | 3 of 4 |
| `divchain` (F) | 1 of 8 | 3 of 4 | 2 of 4 | 4 of 4 |
| **All** | **7 of 56** | **23 of 28** | **19 of 28** | **20 of 28** |
| Gap closed, mean over tasks | 0.03 | 0.50 | 0.36 | 0.35 |
| Beats a plain reply, mean | 0.50 | 0.90 | 0.84 | 0.82 |
| Output tokens a reply, with drafts | 6,900 | 59,900 | 57,800 | 48,000 |
| Cost a reply, with drafts | $0.07 | $0.60 | $0.60 | $0.50 |

- **T2 is confirmed, by the smallest margin the test allows.** Mean difference 0.55 over 7 tasks, exact two-sided sign-flip p = 0.031. With one task at zero that is the smallest p this data could give, and one task going the other way would have failed it. The 95% interval is 0.19 to 0.88 by inverting the exact test; the scorer's interval from resampling tasks, 0.30 to 0.79, is too narrow with 7 tasks. It is the only planned test of the study, and it compares against a plain request at default effort, which wrote about an eighth of the tokens (see "More thinking").
- **It did not hold in every family.** On `worst` beat the drafts gave 0 of 4. The replies were short, and three of the four repeated a draft's values.
- **More thinking.** Effort `high` did as well or better at the same output tokens on average (59,900 against 57,800 and 48,000). The match is of means over tasks, not task by task: on `spread` and `heilbronn` effort `high` wrote about 78,000 tokens against 32,000 to 35,000 for beat the drafts with its drafts, and on `addchain` 51,000 against 73,000. Beat the drafts minus effort `high`: original -0.14 (p = 0.63), gap closed -0.15 (p = 0.50). Level 4 minus effort `high`: -0.11 (p = 0.66) and -0.15 (p = 0.30). Seven tasks cannot tell these apart, so the reading is "no better than effort `high`", not "worse".
- **More sampling.** The figure is the chance that an arm's reply beats the best of k plain replies, ties counted half, with k from the tokens ratio and capped at 7. One half means "as good as keeping the best of k plain replies". Effort `high` 0.75, beat the drafts 0.68, level 4 0.67, so ahead of one half by 0.25 (p = 0.016), 0.18 (p = 0.078, below one half on `worst`) and 0.17 (p = 0.016). The scorer prints a different comparison, the arm against a plain reply's own chance of beating the best of k others (ahead by 0.48, 0.43 and 0.42, each p = 0.016); that shows the arm is better than one plain reply, not that it is better than sampling. The arms' tokens were more than 7 times plain's in most cells, so best of 7 is fewer samples than the same tokens would buy. These are uncorrected and descriptive.
- **Wrong answers.** None in the 84 replies of the three arms. Plain: 1 case of 168.
- **Not run.** Keep going alone was not run on Sonnet. The 14 optional calls at effort `xhigh` were not run.

### Results on Opus (16 December 2026)

72 calls, $83.97, 3 tasks in 2 families. **Descriptive only; no test.** The plan had 4 tasks. The fourth (`snake`) was dropped on cost before any Opus answer was scored: the quote for the Opus part had failed (68 of 96 calls cost $79.37, against a quote of $67 to $88 for all 96). Its 12 calls already made ($12.56) are in the records and in no figure. A refused call counts as not original and as wrong.

| Task (family) | Plain | Effort `high` | Keep going | Beat the drafts | Level 4 |
|---|---|---|---|---|---|
| `spread` (E) | 0 of 8 | 1 of 4 | 1 of 4 | 3 of 4 | 3 of 4 |
| `heilbronn` (E) | 1 of 8 | 2 of 4 | 2 of 4 | 3 of 4 | 2 of 4 |
| `divchain` (F) | 1 of 8 | 2 of 4 | 1 of 4 | 3 of 4 | 3 of 4 |
| **All** | **2 of 24** | **5 of 12** | **4 of 12** | **9 of 12** | **8 of 12** |
| Refused calls | 0 of 24 | 0 of 12 | 4 of 12 | 1 of 12 | 3 of 12 |
| Gap closed, mean over tasks | 0.02 | 0.26 | 0.14 | 0.40 | 0.41 |
| Beats a plain reply, mean | 0.50 | 0.75 | 0.46 | 0.78 | 0.62 |
| Output tokens a reply, with drafts | 13,400 | 68,600 | 52,100 | 152,800 | 124,900 |
| Cost a reply, with drafts | $0.27 | $1.38 | $1.05 | $3.11 | $2.55 |

- **No p-value is quoted as evidence.** With 3 tasks the smallest p the sign-flip test can give is 0.25.
- **More thinking is not separated from more tokens.** Beat the drafts gave more original replies than effort `high` on all three tasks, but used about 2.2 times its output tokens once drafts are counted (level 4 about 1.8 times). Effort `high` was the only raised effort run on Opus in the batch, so there is no plain arm at matched tokens. A plain arm at effort `xhigh` was tried in a follow-up run after scoring and was refused (below). Read from the records after the fact, the better of two plain replies at effort `high` is a closer comparison; see "Read from the records after review round 6", below.
- **More sampling.** Chance of beating the best of k plain replies, where one half means "as good as the best of k": beat the drafts 0.68 (above one half on all three tasks), effort `high` 0.58, level 4 0.53 (0.60, 0.50, 0.50), keep going 0.32 (below one half on all three). So on Opus only beat the drafts is clearly ahead of sampling; level 4 is level with it and keep going is behind.
- **Refusals.** 8 of the 36 calls of the three mechanisms were stopped by Claude's safety check after 4 to 34 minutes, none of the 36 plain and effort `high` calls. None on `spread`. They cost $18.82 and were not run again. No answer that was given was wrong. All 8 carry the label "reasoning_extraction", which by its name is a check against drawing out the model's reasoning, not a check on the subject. Seven more calls logged one stop and still replied (2 each of keep going, beat the drafts and level 4, and 1 at effort `high`). The stops go with long replies: over the batch and the pricing step, on both models, no call under 20,000 output tokens logged one (0 of 110) and every call over 150,000 did (8 of 8). The mechanisms' replies were the longest, so part of the difference in refusals may be length.
- **Keep going alone** (the skill's level 2 for a better answer) was the weakest arm: 4 of 12, a third of its calls refused.
- **"Original" is thin on `divchain`.** Opus's plain replies already reach the best known on two of the three cases, and every original reply there is the same one step (77 against 76 on the third case).

### A reference value corrected after scoring (16 December 2026)

`lab/families.py` gave the best possible value for `spread`, n = 13, as 0.366025. An Opus reply reached a checked 0.366070, which showed the value was wrong. Specht's table of circle packings in a square (packomania.com) gives 0.366096, and the file now has it. Only "gap closed" on `spread` used the value: Sonnet's figures moved in the third decimal, and Opus's gap closed for beat the drafts went from an impossible 2.42 to 0.40. Counts of original replies, "beats a plain reply", the sampling control and T2 do not use reference values. All 912 checked values of the study were then compared with their references, and none is better than its reference. `heilbronn`'s references for n = 7 and n = 9 are as recalled from a paper and were not looked up.

### Follow-up runs after scoring (16 and 17 December 2026)

Two small runs were added after the third study was scored. They were planned before their calls (`study3-plan.md`, "Follow-up runs after review round 5") and are not part of the batch. Code `lab/study3follow.py`, records `results/study3-follow.jsonl`, score `results/study3-follow-score.txt` and `.json`.

- **Follow-up A: beat the drafts at effort `high`, Sonnet.** The same 7 tasks, 4 calls each, 28 calls, shown the same drafts as the batch's beat-the-drafts calls. One test fixed in advance (T3): per task, the share of original replies minus that of a plain request at effort `high`, by the exact two-sided sign-flip test over 7 tasks. Original replies 23 of 28 against 23 of 28. Mean difference 0.00, p = 1.00, interval -0.38 to 0.25. By the reading fixed in advance: **not shown to add to effort `high`.** T3 is a planned follow-up, not part of the confirmatory family; T2 stays the only confirmatory test.
- **Described beside it.** Gap closed 0.61 against 0.50 (difference 0.11, p = 0.44, interval -0.03 to 0.29). 5 of 28 calls were refused by the safety check after 280,000 to 476,000 output tokens (`heilbronn` 3, `queens` 1, `snake` 1); plain at effort `high` had no refusal. Every reply that was given was original, so all 5 misses are refusals. Tokens with drafts counted: 161,000 a call against 60,000 (2.7 times). Cost $1.64 a call against $0.60. Against beat the drafts at default effort: original +0.14 (p = 0.63), gap closed +0.26 (p = 0.25). Against keeping the best of 7 plain replies: 0.69, read against one half (p = 0.13).
- **Follow-up B: a plain request at effort `xhigh`, Opus.** 12 calls were planned, on `spread`, `heilbronn` and `divchain`. It was stopped after its 2 price-check calls: both were refused by the safety check, after 143,000 and 166,000 output tokens ($6.28). Nothing is scored. A plain Opus arm near the mechanisms' tokens could not be had this way. The Opus comparison against thinking longer stays open, and Opus is refused on long replies even with no mechanism in the prompt.
- **Cost.** $39.82 recorded for A (quoted $20 to $30; the cap was raised twice on the user's word). Two calls timed out and replied on rerun. Perhaps $10 to $15 of usage was not recorded. Follow-ups: 32 calls made, $46.10 recorded.
- **The skill's shipped text was unchanged at this point.** A draft of new text existed then. It was frozen and run on 17 December ("A second revision, and its retest", under The skill, tested).

### What it says

- **Beat the drafts gave more original replies than a plain request on new kinds of task on both models:** Sonnet 19 of 28 against 7 of 56 (a confirmed planned test over tasks, though not in every family: 0 of 4 on `worst`), Opus 9 of 12 against 2 of 24 (descriptive, 3 tasks).
- **On Sonnet, a plain request at effort `high` does as well or better at the same mean tokens.** This agrees with the frozen-skill runs, where no level was supported on Sonnet. So on Sonnet the skill's levels 3 and 4 are not shown to buy anything over raising the effort on scored tasks like these (the interval for beat the drafts minus effort `high` runs from -0.63 to +0.50). A level together with effort `high` was not run in the batch. In a follow-up run after scoring, beat the drafts at effort `high` is not shown to add to effort `high` (below).
- **On Opus the two draft-showing levels gave more original replies than effort `high`,** at about twice the price (beat the drafts 2.25 times, level 4 1.85 times) and with 4 of their 24 calls refused. Whether they beat thinking longer at equal tokens is not answered: a plain Opus arm at effort `xhigh` was tried in a follow-up run after scoring and was refused (below). Read from the records after the fact, at equal tokens (the better of two effort `high` replies) this was not shown; see "Read from the records after review round 6", below.
- **Against keeping the best of up to 7 plain replies,** beat the drafts was ahead on both models (by 0.18 on each; not significant on Sonnet, no test on Opus). Level 4 was ahead on Sonnet and level with it on Opus; keep going on Opus was behind. More plain samples are therefore not ruled out as the explanation for level 4 and keep going on Opus.
- **"Original" here means better than the model's own plain replies on a problem with a known best,** not new to the world. Many original replies reach the published best that plain replies missed (every `addchain` reply at effort `high` and beat the drafts on Sonnet; every original `divchain` reply on Opus). Whether the model recalled these or worked them out is not separated.
- **The mechanisms did not produce wrong answers,** apart from refused calls, which count as wrong.

### Limits

- **Samples.** 4 replies a cell. Sonnet: 7 tasks and one test. Opus: 3 tasks in 2 families, one task dropped on cost, no test.
- **The Sonnet task set was fixed after the pilot's plain replies were seen,** though by a rule written before them.
- **"Original" is measured against the same model's own plain replies.**
- **Tasks are small mathematical and combinatorial constructions** with a program as checker. Open-ended work is not covered.
- **Time.** All calls were made over two days.
- **Cost.** Pilot 69 calls, $16.75; pricing 22 calls, $18.93; batch 224 calls, $136.13. In all 315 calls, $171.81. The two follow-ups run after scoring (Part 4) add 32 calls and $46.10 recorded, so 347 calls and $217.91 with them.

## Part 5: the third study repeated on an OpenAI model (21 December 2026)

Parts 1 to 4 ran on Claude models only. This part repeats Part 4 on an OpenAI model, to see if its two results (beat the drafts beats a plain request; a plain request that thinks longer does as well) belong to one vendor's models. It was run after the six review rounds, so no review covers it.

**Setup.** Plan `gpt-plan.md`, written before the first call, with each change dated and with what was known when it was made. Runner `lab/gpt_study3.py`. The calls were made by OpenAI's Codex command line (0.171.0-alpha.13.2) on a ChatGPT subscription, and the batch was driven by Codex working from the plan and stopping at each checkpoint for review. Each call ran in a new empty folder with tools, search, memory, plugins and user settings off; a call with any event other than a message would have been void, and none was. Codex's own system instructions stay in place, where the Claude calls used a minimal replacement system prompt. Tasks, checkers, prompt texts, the rotation of drafts, the pilot rule and the definition of original are those of Part 4, unchanged: `lab/families.py` and `lab/study3.py`.

**Two pilots.** The first pilot ran on gpt-6.3-astra, the first model in the login's list, at its default effort `medium`: 36 plain replies, 130,341 output tokens. Its plain replies reached the best known value on 9 of the 12 tasks, and the keep rule kept 3 (`spread`, `heilbronn`, `snake`). Three tasks cannot give a test, so no mechanism was run on that model. The second pilot ran on gpt-6.2-astra, the next model in the list, at its default effort `low`: 36 plain replies, 36,297 output tokens, 7 tasks kept (`queens`, `no3line`, `addchain`, `spread`, `heilbronn`, `snake`, `divchain`). Six of these are among Sonnet's seven; `no3line` takes the place of `worst`. Only plain replies had been scored when the model was changed.

**The batch (112 calls).** On each kept task: 8 plain replies at effort `low`, 4 plain at effort `medium`, 4 beat the drafts at effort `low`, each shown three of the batch's plain replies in rotation. Before the first batch call the plan's two Holm-corrected tests were replaced by one confirming test, as in Part 4, because seven tasks could pass the first Holm threshold only if every task differed in the same direction.

**The follow-up (56 calls).** Decided after the batch was scored, because beat the drafts had used 2.7 times the tokens of the raised arm. 4 plain replies a task at effort `high` and 4 at `xhigh`. The matched arm was fixed by rule before any new reply was judged: the lower level whose mean tokens reach those of beat the drafts with its drafts (9,230). That was `high`.

| Arm | Effort | Original replies | Gap closed | Original replies at the best known value | Wrong case answers | Output tokens a reply, drafts counted | Of which reasoning in the call itself |
|---|---|---|---|---|---|---|---|
| Plain | `low` | 5 of 56 | 0.021 | 1 | 3 of 168 | 1,282 | 984 |
| Plain | `medium` | 10 of 28 | 0.217 | 7 | 0 of 84 | 3,457 | 3,145 |
| Beat the drafts | `low` | 26 of 28 | 0.512 | 18 | 1 of 84 | 9,230 (5,423 in the call itself) | 5,106 |
| Plain | `high` | 28 of 28 | 0.759 | 20 | 0 of 84 | 11,946 | 11,617 |
| Plain | `xhigh` | 28 of 28 | 0.825 | 21 | 1 of 84 | 17,618 | 17,288 |

Original replies by task, of 8 for plain at `low` and of 4 elsewhere:

| Task | Plain, `low` | Plain, `medium` | Beat the drafts | Plain, `high` | Plain, `xhigh` |
|---|---|---|---|---|---|
| `queens` | 0 | 1 | 4 | 4 | 4 |
| `no3line` | 1 | 3 | 3 | 4 | 4 |
| `addchain` | 1 | 3 | 4 | 4 | 4 |
| `spread` | 1 | 1 | 4 | 4 | 4 |
| `heilbronn` | 0 | 0 | 4 | 4 | 4 |
| `snake` | 1 | 1 | 3 | 4 | 4 |
| `divchain` | 1 | 1 | 4 | 4 | 4 |

- **G1, the one confirming test: confirmed.** Beat the drafts minus plain at effort `low`, share of original replies by task: mean 0.84, exact two-sided sign-flip p = 0.016, 95% interval 0.62 to 1.00 by inverting the test. Beat the drafts used 7.2 times the tokens of a plain reply.
- **G2, secondary, no correction.** Beat the drafts minus plain at effort `medium`: mean 0.57, p = 0.031, interval 0.25 to 0.88. Beat the drafts used 2.7 times the tokens, so G2 is not a comparison at equal tokens.
- **G3, secondary, no correction, chosen after the batch was scored.** Beat the drafts minus plain at effort `high`: mean -0.07, p = 0.50, interval -0.25 to 0.00. **Not shown to differ.** Effort `high` used 1.29 times the tokens of beat the drafts. Its gap closed is 0.76 against 0.51; no test was planned on that measure.
- **Read after the fact: more samples.** The best of three replies at effort `medium` (10,370 tokens) is original in 20 of 28 triples, against 26 of 28 for beat the drafts (mean difference 0.21, p = 0.31). The triples of a task share replies.
- **The prompt drew reasoning at the same setting.** At effort `low` a beat the drafts call reasoned for 5,106 tokens against 984 for a plain call.
- **No reply is above a best known value** in any arm. Of beat the drafts' 26 original replies, 18 reach the best known value. On `spread` and `heilbronn` one reply in all the arms reaches it (on `spread`, at effort `xhigh`).
- **No call failed, was refused or was repeated** in the 168 calls of the batch and follow-up.

**What it says.** On gpt-6.2-astra the two results of Part 4 come out the same way. Showing three plain answers and asking for one that beats them gives far more original replies than a plain request. A plain request given about as many tokens to think gives as many or more. On this model the prompt was the cheaper of the two by about a fifth, and effort `high` closed more of the gap.

**Limits.**

- **G3 and its arms were chosen after the batch's results were known.** The rule for picking the matched arm was written before the new replies were judged.
- **Tokens are matched on average and only roughly:** effort `high` used 29% more than beat the drafts.
- **The count of original replies is at its ceiling** at effort `high` and `xhigh`, so it cannot order those arms. Gap closed can.
- **One model, 4 replies a cell, seven tasks kept after the pilot's plain replies were seen** (by the rule of Part 4). All calls on one day.
- **Set-up differs from Part 4:** Codex's system instructions, a different scale of effort levels, different tokenisation. Figures are not to be compared across the two vendors.
- **gpt-6.3-astra was not tested with any mechanism.** Its plain replies left room on 3 of 12 tasks.
- **No price is recorded.** The subscription reports tokens only: 1,314,875 output tokens over the 240 calls of the two pilots, the batch and the follow-up.

Records: `results/gpt-pilot.jsonl`, `results/gpt-6.2-astra-pilot.jsonl`, `results/gpt-6.2-astra-batch.jsonl`, `results/gpt-6.2-astra-follow.jsonl`. The runner's scores are `results/gpt-6.2-astra-score.txt` and `results/gpt-6.2-astra-follow-score.txt`. `python3 -B lab/gpt_rescore.py` scores all of it again from the records with the functions of Part 4, and its output, `results/gpt-6.2-astra-rescore.txt`, agrees with the runner's.

## The skill, tested

Three test cases from 8 December 2026, before the skill was renamed and its levels renumbered, each run once with the combined skill of that date and once with the previous version of the skill, on Claude Fable 5.2 subagents (a model outside both studies), graded by a separate subagent against written requirements (`skill/test-results/`).

| Case | Combined skill | Previous skill |
|---|---|---|
| A larger set with no three numbers in progression, with a checker | 6 of 6 | 6 of 6 |
| Names for a bookshop cafe, after a complaint about generic ones | 6 of 7 | 7 of 7 |
| A prompt for a pipeline whose outputs all look alike | 8 of 8 | 5 of 8 |

This is weak evidence. Both versions found the same 27-number set, the largest possible, so the first case does not separate them. The third case's requirements were rewritten for the combined skill, which favours it. The requirements check that the skill was followed, not that the answers were better. A run with no skill at all was made earlier and not graded. No case checks that the skill stays quiet when it should.

### The installed skill, run inside Claude Code (9 December 2026)

The tests above attach texts to prompts or grade a model's account of what it did. This batch ran the installed skill the way a person would, with `claude -p` under Claude Code's own system prompt on Sonnet and Opus, and counted what happened with programs. The plan was written before the first call (`skilluse-plan.md`). 128 calls, all usable, none refused, $18.34 (`results/skilluse-*.jsonl`, `lab/skilluse.py`). The model had the skill, file reading and subagents, and no shell. Calls without the skill ran the same way with skills switched off.

| Part | What was compared | Result |
|---|---|---|
| A scored task (the divisor bound), skill asked for at level 3 | Original replies with rounding removed, skill against no skill, both models pooled | 8 of 12 against 1 of 12, p = 0.009 |
| Three open requests, skill asked for at level 2 | Items also found in plain replies, over six request-and-model cells | Lower with the skill in 6 of 6 cells: 10% against 56% |
| 20 prompts that never name the skill, each on both models | Whether the skill started | On 10 of 10 that should start it and 0 of 10 that should not, on each model |

All three met the bar the plan set. What qualifies them:

- **The scored result is Opus's.** Opus with the skill was original in 6 of 6 calls, against 1 of 6 without. Sonnet was original in 2 of 6, against 0 of 6, and in those six calls it never started its draft writers (next point).
- **Running the skill found two faults in its level 3 step, and both were fixed during the batch.** The step told the model to hand its draft writers the request unchanged. When the request itself calls for the skill, Opus's draft writers picked the skill up too and started their own drafts: 21 subagent calls and $1.04 for five names. A sentence added to stop that was then read by Sonnet as addressed to itself, and it started no draft writers in 6 of 6 calls. After a rewording, Sonnet started them in 4 of 6 further calls. Both changes are dated in the plan, and the calls made before each stay in the record.
- **With drafts, Sonnet beat them only by rounding.** In the four later calls that had drafts, all three drafts gave the bound that is already the best plain one, and Sonnet's answers rounded it down: 0 of 4 original with rounding removed. Over all twelve Sonnet calls with the skill, 3 were original. This is well below the 15 of 18 found when the drafts shown were the three best verified ones.
- **The repeat of the fault was barely tested.** After the fixes, only two of the twenty calls where the skill started on its own went on to make drafts. No draft writer called the skill in those two, or in any other call made after the first fix.
- **On open requests the one line did most of the work.** Overlap with plain replies was 56% with no skill, 25% with the one line and 10% with the skill. The skill was lower than the one line in 3 cells, higher in 1 and level in 2, and the difference is on names, where the one line did little. The skill cost six to seven times as much per call ($0.08 against $0.014 on Sonnet, $0.18 against $0.027 on Opus).
- **Stated limits.** Replies kept the requested number of items and word limit in 18 of 18 calls with no skill, 17 of 18 with the one line and 16 of 18 with the skill.
- **Opus started a fourth subagent in every level 3 call,** to check its bounds with a program. It had no shell, so no program was run, and the replies say so. In an install with a shell it would run.
- **Cost of level 3 on Opus.** A median of $1.12 and 33,000 output tokens a call on the scored task, against $0.06 without the skill.
- **Limits.** The scored task is one the mechanisms were chosen on. Six calls per arm and model, three per cell on open requests, one call per trigger prompt and model. The trigger prompts were written by the author of the skill's description. Other skills were installed on the machine; one near-miss prompt started a different skill on Sonnet. The skill was renamed from creativity-engine to creativity-booster during the batch: the scored part ran under the old name, the other two under the new one.

### The frozen skill, run again as installed (9 and 10 December 2026)

The fourth round of reviews said that the shipped text matched no tested version, that most levels had never been run as installed, that the level the skill picks unasked had not been scored, and that the trigger prompts were the author's own and run once each. This batch answers those points. The skill's text was frozen and its hash recorded, and the parts, tests and bars were written before the first call (`skillfrozen-plan.md`). The setup is the one above: `claude -p` under Claude Code's own system prompt, with the skill, file reading and subagents, and no shell. 230 calls, all usable, $99.29 (`results/skilluse-fz*.jsonl`).

**Scored part (80 calls).** The two bound tasks of the confirming batch, on which the skill had never been run. Original replies with rounding removed, out of 8 per model (4 per task):

| Arm | Sonnet | Opus |
|---|---|---|
| No skill | 0 | 0 |
| Skill asked for at level 2 | 1 | 3 |
| Skill asked for at level 3 | 2 | 5 |
| Skill asked for at level 4 | 1 | 6 |
| No skill, effort `xhigh` | 6 | 7 |

- **Of six planned tests, one passed:** level 4 on Opus (6 of 8 against 0 of 8, p = 0.042 after Holm's correction over the six). No level was supported on Sonnet.
- **Thinking longer did as well as the skill or better on both models.** By the plan's own rule, no level was shown to do more than raised effort. A call at `xhigh` cost $0.34 to $0.53 on Sonnet and $2.60 to $3.25 on Opus, against $0.23 to $0.27 and $1.47 to $1.94 for level 4, and two of ten Opus calls at `xhigh` ran past a $5 cap and had to be run again.
- **Permutations gave almost nothing.** Over both models, the three levels gave 3 original replies in 24 calls there, against 15 in 24 on graphs. This repeats the confirming batch.
- **Sonnet often did not fetch its drafts.** At levels 3 and 4 it started no draft writer in 6 of 16 calls.

**Level not named (30 calls).** The request plus one sentence asking for originality, with neither the skill nor a level named. The skill was called often enough to meet its two bars, but the third was not met: whatever the request, it ran level 2 in nearly every call, where its text said level 1 for an open request and level 3 for a scored one. On the scored tasks it started no draft writer in any of the 10 calls where it ran.

**Trigger part (120 calls).** Thirty prompts by a different writer from the description's author, each sent alone, twice per model. The skill was called on 19 of 20 Sonnet calls and 18 of 20 Opus calls where the prompt asked for originality (bar: 16), and on 0 of 20 on each model where it did not (bar: at most 2). All three misses were on the one prompt with a score to beat. On ten ordinary requests for ideas or names with no sign either way, it was called in 18 of 20 Sonnet calls and 12 of 20 Opus calls. The writer had the skill's description in its context, so the prompts are not an outsider's.

**A revision, and a retest (54 calls, $24.93, `results/skilluse-fz3*.jsonl`).** After the batch the text was changed in six places: the default levels (level 2 for an open request, level 4 for a scored one), the closing line, getting the drafts as the first step of level 3 with the exact text to send, leaving the closing line out on strict formats, and a section that puts more thinking first on a scored task. It was frozen again, and four bars were fixed before the first call. One was met:

| Bar | Result |
|---|---|
| With no level named, the skill is called often enough (5 of 6 scored, 7 of 9 open, per model) | Not met: Sonnet 4 of 6 on the scored tasks; the other three counts passed |
| With no level named, a draft writer is started in two thirds of scored-task calls where the skill runs | Not met: 0 of 9 (0 of 10 before the revision) |
| Sonnet starts three or more draft writers in 13 of 16 calls at levels 3 and 4 | Not met: 4 of 16 (8 of 16 before) |
| Opus at level 4 gives an original reply in 5 of 8 calls | Met: 8 of 8, with three draft writers sent the request word for word in all 8 |

- **What holds on both texts:** Opus at level 4, asked for by name: 14 original replies in 16 calls over the two texts. And the trigger result, since the description did not change.
- **What does not:** the level the skill picks when none is named (it runs level 2 on a scored task, against its text), and Sonnet fetching its drafts. On the fourth text Sonnet fetched its drafts in 8 of 8 calls at level 3 when asked, and with no level named it still started none (0 of 5).
- **What the revision did fix on Sonnet:** the closing line now says what was run. Before, 5 of 6 calls with no drafts still closed with "level 3" or "level 4"; after, none did. And the request reached the draft writers word for word in 3 of the 4 calls that had them, against 0 of 10.
- **The six changes rested on a guess about causes,** that the closing line's example and the position of the draft step were pulling calls to level 2. The retest did not bear that out.
- **A cost cap on each call may be part of why Sonnet skipped its drafts, and not most of it.** Four Sonnet replies in the retest gave "a budget" as the reason, and no prompt mentions one; the runner caps each call's cost. Eight more Sonnet calls at level 3 with no cap started the draft writers in 4 of 8, against 1 of 8 with the cap (p = 0.28), and none mentioned a budget. Sonnet still skipped the drafts in half of them, and only 2 of the 8 replies were original, 1 of them from a call with drafts. These eight calls had no bar and cost $1.67.
- **The text as shipped** (10 December) is the retested text with its statements of results brought up to date and no instruction changed. In that form it was not run. It was replaced by the fourth frozen text, which was run (next subsection).
- **Limits.** Two tasks, both bounds in a fixed vocabulary, 4 calls per cell. No shell. The retest's bars were set by the author of the changes, after seeing the first batch. The first batch broke its own stop-on-fault rule once, with the owner's agreement: the trigger part was run on a text already known to have the level fault. Both departures are dated in the plan.

### A second revision, and its retest (17 December 2026, 54 calls, $37.38, `results/skilluse-fz4*.jsonl`)

After the third study and its follow-ups the text was changed in seven places and frozen again (the fourth frozen text, `97ae602f…`). The default for a better answer became level 3. Level 2 on a scored task is for when drafts cannot be had. The checker loop was added to a level's work. The effort advice follows the third study, and a level and raised effort are one or the other. A declined level 4 call is answered at level 3 with a line saying so. Picking the best of several plain answers is no longer listed as useless when a program scores them. The installed text was run as installed, with five bars fixed before the first call (`skillfrozen-plan.md`). All 54 calls gave a usable reply. Four bars were met and bar 2 was not.

| Bar | Needed | Got | Met |
|---|---|---|---|
| 1. Skill called, no level named | 5 of 6 bound, 7 of 9 open, each model | Sonnet 5 of 6 and 9 of 9, Opus 6 of 6 and 9 of 9 | Yes |
| 2. Draft writer started, no level named, scored task | two thirds of calls where the skill ran | 5 of 11 (Opus 5 of 6, Sonnet 0 of 5) | No |
| 3. Sonnet, level 3 named, three or more draft writers | 7 of 8 | 8 of 8 | Yes |
| 4. Opus, level 4 named, original reply | 5 of 8 | 7 of 8 | Yes |
| 5. Opus, level 3 named, original reply | 5 of 8 | 6 of 8 | Yes |

- **Sonnet at level 3 was original in 4 of 8 calls,** all four on `graphs` and none on `permutations`. Fetching the drafts is now reliable on Sonnet when the level is named. It is not shown to make Sonnet's replies original. On Opus, original replies on `permutations` were 0 of 4 at level 2, 1 of 4 at level 3 and 2 of 4 at level 4 on the second text, 4 of 4 at level 4 on the third, and 3 of 4 at level 3 and 3 of 4 at level 4 on the fourth. The rise is not explained (see "Read from the records after review round 6", below).
- **Opus with no level named was original in 5 of 6 calls,** at a median $1.49 a call against $0.83 on the third text (over all 6 calls; $0.92 over the 5 where the skill ran), when it fetched no drafts.
- **Bar 3 is suggestive, not shown.** Sonnet's cells changed the text and dropped the cost cap together. Against the nearer comparison, the third text with no cap (4 of 8), the 8 of 8 gives Fisher's exact test, two-sided, p about 0.08.
- **Bars 4 and 5 had no control run at the same time.** They are absolute thresholds, and the no-skill and `xhigh` figures come from an earlier batch on another text. They show that levels 3 and 4 still work on Opus, not that they beat raised effort.
- **No skill-off arm with the same sentence was run.** The no-level-named prompts end with a sentence asking for more original answers ("Give me more original ones"), so Opus's 5 of 6 cannot be put down to the skill alone.
- **The closing line got rarer with no level named.** On the bound tasks it is in 1 of 5 Sonnet replies and 2 of 6 Opus replies where the skill ran (third text: 4 of 4 and 5 of 5).
- **Not tested (four of the seven changes):** the effort advice, the rule that a level and raised effort are one or the other, the instruction for a declined level 4 call, and the note that picking the best of several plain answers is no longer listed as useless.
- **Limits.** 3 or 4 calls a cell. The bars were set by the person who made the changes. Sonnet's cells changed the text and the cost cap at once (no cap this time), so a change there cannot be put down to the text alone. No significance test was run.
- **The supported advice for Sonnet is to name the level.** What follows from bar 2 is the user's decision.

## Read from the records after review round 6 (no new calls)

These are after-the-fact readings of records already held. Their definitions were written in `decision-log.md` before the programs ran, but after the batches were scored and after reviewers had looked. None is a planned test, and none can confirm a claim. The planned results above stand as they were. The program first gave the scorer's own figures again from the records: 199 figures, all equal.

- **Answers that repeat a shown draft.** Sonnet, beat the drafts: 31 of 84 cases equal a shown draft's value (12 at the best known value, 19 below it); level 4, 36 of 84 (13 and 23). On Opus, 16 of 33 and 12 of 27. Caution: plain replies that never saw those drafts match them more often (0.63 to 0.70 of cases), because plain replies are much alike. Equal values are not proof of copying.
- **What the original replies are.** Reaching the best known value against only improving on plain: Sonnet plain 2 and 5, effort `high` 11 and 12, beat the drafts 8 and 11, level 4 6 and 14. Opus plain 0 and 2, effort `high` 2 and 3, beat the drafts 3 and 6, level 4 3 and 5. No reply went above a best known value. Many original replies are one answer: on Sonnet's `addchain` all 14 give the same three values.
- **The better of two plain replies at effort `high`, Opus, 3 tasks.** An original reply in 13 of 18 pairs, about 137,000 output tokens a pair. One level 3 reply with its drafts: 9 of 12, about 153,000 tokens. One level 4 reply: 8 of 12, about 125,000 tokens. So at equal tokens the levels are not shown to beat thinking longer on Opus. The reading is on 3 tasks and 18 pairs that share replies. On Sonnet, 40 of 42 pairs, against 23 of 28 for one reply at effort `high`.
- **Scored against plain replies the arm did not see.** Sonnet: beat the drafts 20 of 28 (planned 19), level 4 23 of 28 (20). Opus: 9 of 12 and 8 of 12, as planned. T2 gives 0.536 (planned 0.554); T3 gives -0.036, p = 1 (planned 0.000, p = 1). They come out the same. On Opus, effort `high` moves from 5 to 8 of 12 with the choice of pool.
- **Open requests of the retest** (18 replies an arm). Share of items also in the retest's own no-skill replies, by the two matching rules: no skill 21% and 56%; level 2 named 10% and 14%; fourth text with no level named 0% and 1%. Replies within the stated limits: 16 of 18 on the fourth text; both misses are Sonnet gift replies with 9-word items against a limit of 8. By the looser rule every fourth-text cell has an answer in 2 or more of its 3 replies. The 56%, 25% and 10% figures given earlier are against a different, larger pool; against the installed batch's own no-skill replies the same rule gives 21%, 14% and 10%.
- **Opus on `permutations` across the texts.** Original replies at levels 3 and 4 together went from 3 of 8 on the second text to 6 of 8 on the fourth. The cost cap, the model, the CLI version and the draft-writer set-up were the same in those cells; the text differed. The rise is not explained: four calls a cell cannot tell a change in the text from chance.

Code and output: `lab/study3extra.py` and `results/study3-extra.txt`; `lab/skilluse_extra.py` and `results/skilluse-extra.txt`.

## What the reviews asked for, and what was done

Six rounds of five simulated reviewers (`reviews.md`): 5.4, 6.0, 6.0, 6.4, 6.4 and 6.5 of 10 for the research, and 5.8, 5.7, 5.0, 5.4, 5.0 and 5.5 for the skill. The fourth round was before the frozen-skill batch and the third study; the fifth (16 December 2026) was after both; the sixth (17 December 2026) was after the two follow-up runs and the fourth frozen text's retest. The table below is what round 4 asked for. What round 5 found is in `reviews.md`: the research figures held and three readings of them were corrected, and the skill's rating fell because its text had not taken in the third study. The text was brought up to date and run on 17 December (above, under The skill, tested).

What round 6 found is also in `reviews.md`. The figures held again. The skill's rating rose because the shipped text is now a text that was run as installed. It stayed low for these reasons: with no level named Sonnet starts no draft writer; no level is shown to beat raised effort on Sonnet; four of the seven changes were not run; the retest had no control at the same time and no shell; and the frozen text states results the retest has since changed (listed in `skillfrozen-plan.md`). All five reviewers said to write the research up as it is, and that the skill is not ready for public release. The document errors they found are corrected. The analyses they proposed that need no model call (answers repeating a shown draft's value, a sort of what the "original" replies are, Part 4 re-scored against plain replies that were not the arm's own drafts, best of two effort-`high` Opus replies) are done, and are in "Read from the records after review round 6 (no new calls)", above. Two more were done there: the open requests of the retest, and Opus on `permutations` across the texts.

| Asked | Status |
|---|---|
| A control that only asks for answers different from the drafts | Done: batch 19 and the puzzle cross-test (Part 3) |
| Tests that do not treat replies sharing drafts as independent | Done: two-sided sign tests over request-and-model cells (`lab/opencells.py`) |
| Re-score with rounding removed | Done (`lab/robust.py`), and confirmed independently by all five second-round reviewers. Sonnet's figures are given both ways |
| Count refusals in denominators | Done: Opus on constructions is 4 of 6; Opus at maximum effort is 8 of 12 launched |
| Soften the "do not bother" list, which was tested only on scored tasks | Done in the skill |
| A fallback when drafts cannot be had | Changed: for open requests the fallback is candidates and a critic |
| Related work | Added below |
| The page and the skill disagreed on level 4 | Fixed |
| Say which of the skill's texts were tested as worded | Done, and the keep-going and level 4 texts were then run as worded on the bound tasks |
| Run the skill end to end, with and without | Done: the installed skill inside Claude Code against no skill, on a scored task and three open requests, 84 calls. It also exposed two faults in the level 3 step, since fixed |
| Judge quality and fit on open requests, blind | **Set aside.** A model panel was run and is not used: quality on open requests is a matter of taste (see the controls in Part 3) |
| A bare "be unusual" control on open requests | Done, and on the puzzles and bound tasks too. It matched the critic for a different answer and did nothing for a better one |
| A separate set of drafts for each reply (replies in a cell share one set) | Done on open requests: the same result, with less repetition |
| A compute-matched control | **Partly.** From existing runs, beat the drafts matches plain at maximum effort at a tenth to a fifth of the output. In the confirming batch keep going on Opus beat plain at high effort (13 of 40 against 1 of 40), but wrote about twice as much on the task where it worked, so tokens are still not matched. The third study then compared arms at counted output tokens (the row "A token-matched plain arm", below) |
| A confirming batch on new tasks, planned in advance | Done: two new tasks, 416 calls, four tests fixed beforehand and all confirmed in the pooled count; three of the four rest on one task (Part 3) |
| Check when the skill triggers, and that it stays quiet otherwise | Done: 20 prompts on both models; the skill started on 10 of 10 that should start it and 0 of 10 that should not |
| A frozen skill text, run again as installed at every level | Done, without a shell: levels 2, 3 and 4 on two bound tasks, both models, 80 calls. One of six planned tests passed (level 4 on Opus). Level 1, the checker loop and "answers already given" were still not run as installed. The fourth frozen text was run as installed on 17 December at levels 3 and 4 and with no level named (54 calls, bar 2 not met); level 1 and the checker loop are still not run as installed |
| Score the level the skill picks when none is named | Done, three times: on the first two texts it ran level 2 whatever its text said and fetched no drafts on a scored task. On the fourth text Opus fetched drafts in 5 of 6 calls and Sonnet in 0 of 5 |
| Trigger prompts by someone else, with repeats | Done: 30 prompts by another writer, twice per model. Both bars met. The writer had seen the description |
| A plain arm at raised effort (`xhigh`) beside the skill | Done in the frozen-skill batch: it did as well as any level or better on both models |
| More kinds of task, with the task as the unit | **Partly, in the third study (Part 4).** Seven tasks in five families on Sonnet, with one planned test over tasks (confirmed, p = 0.031). On Opus it is 3 tasks in 2 families and not a test |
| A token-matched plain arm | **Partly.** On Sonnet, plain at effort `high` was compared at the same mean output tokens (not matched task by task) and did as well or better. On Opus there is no plain arm at matched tokens: beat the drafts used about 2.2 times the output tokens of effort `high`, drafts counted. Read from the records after the fact, the better of two plain replies at effort `high` is about level with them ("Read from the records after review round 6", above). A plain arm at effort `xhigh` was tried in a follow-up run after scoring and was refused in both calls |
| A graded measure of how much better an answer is | **Done in the third study:** gap closed and the chance of beating a plain reply, beside the yes-or-no count. Still open: 4 replies a cell, and the Opus part is not a test |

## Related work

None of the mechanisms is a new idea. What this work adds is a controlled measurement on two current Claude models, with correctness checked by program, the finding that the mechanisms split by aim, and a repeat of the third study on an OpenAI model.

- **Beat the drafts** is close to optimisation by prompting (Yang et al., OPRO, arXiv 2309.03409) and to program search with a model in the loop (Romera-Paredes et al., FunSearch, Nature 2023; AlphaEvolve).
- **Keep going** is close to Self-Refine (Madaan et al., arXiv 2303.17651). **The checker's report** is close to Reflexion (Shinn et al., arXiv 2303.11366) and to self-debugging.
- **Candidates and a critic** is a generate-then-select scheme, and brainstorm-then-select prompts are standard advice.
- **Shown examples** make people copy them (design fixation: Jansson and Smith 1991; Smith, Ward and Schumacher 1993). Asked to beat or to differ from shown answers, these models moved away from the shown words; whether they also left the shown patterns was not measured. In the third study a round 5 reviewer counted case answers that repeat a shown draft's answer word for word, about a third of them for beat the drafts and level 4 on both models; the author has not checked that count.
- **Telling people to "be creative"** raises their originality scores (Harrington 1975), and scoring originality by rarity rewards the odd along with the good (Silvia et al. 2008). Both bear on the open-request result here.
- **The originality test** is Graffiti's (Fajtlowicz; see TxGraffiti, arXiv 2409.19379). Fully listed answer spaces as a creativity bench were published as HypoSpace (arXiv 2510.15614).
- **Prompts for diverse ideas** are reported to help on open ideation (Meincke, Mollick and Terwiesch 2024). This work tested its one-call diversity prompts on scored tasks only.

## Limits

- **Quality on open requests is outside what this work measures.** Whether a different answer is better depends on the taste of the person asking. On open requests the only measure is shared words with plain replies; "better" is claimed only where a program scores the answer.
- **Tasks.** Bounds, conditions, one construction task, eleven short-answer puzzles, five open requests answered as short lists, and the third study's seven small constructions (boards, shortest derivations, worst inputs, points in a square, longest paths). Essays, designs, strategies and long work were not tested.
- **"Original" is relative.** It means beating or leaving the model's own plain answers, not being new to the world. A different model has a different default: in the skill's tests a third model's plain drafts opened with "Marginalia", a name the critic text gave Sonnet as the unexpected one in 5 of 6 replies.
- **Small samples.** Usually 5 or 6 answers per mechanism, model and task. About sixty arms were tried across the first two studies, so a single result near p = 0.03 is weak. The confirming batch (20 per arm, tests fixed beforehand) covers only the mechanisms for scored tasks.
- **Two Claude models,** in one month. The skill's own tests ran on a third. Only the third study was repeated on another vendor's model, and on one (Part 5).
- **Third study (Part 4).** 4 replies a cell. Sonnet: 7 tasks, one planned test. Opus: 3 tasks in 2 families, one task dropped on cost, no test. The Sonnet task set was fixed after the pilot's plain replies were seen, by a rule written before them. "Original" is against the same model's own plain replies. The tasks are small mathematical and combinatorial constructions with a program as checker, so open-ended work is not covered. All its calls were made over two days.
- **Simulated reviewers.** The reviews in `reviews.md` are by Claude subagents in role, not by people.

## Where the records are

| Record | Where |
|---|---|
| Every mechanism tested in both studies, and why the skill uses the ones it does | `all-mechanisms.md` |
| First study: full record, puzzles, checkers, and the Sonnet and Opus puzzle answers | `first-study/` (`framework.md` is the record) |
| Second study: every decision, batch, result and correction | `decision-log.md` |
| Each mechanism's exact text, costs and limits | `mechanisms.md` |
| Raw replies, one line per model call | `results/` |
| The confirming batch's plan, written before its first call | `confirm-plan.md` |
| The two plans for running the installed skill, written before their first calls | `skilluse-plan.md`, `skillfrozen-plan.md` |
| The claims in the skill, each traced to a study | `skill/sources.md` |
| Third study: the plan, written before its first call and amended on 15 December | `study3-plan.md` |
| Third study: pilot, pricing, Sonnet part and Opus part, with the reference-value correction | `decision-log.md`, "Third study, part (b)" and "part (c)" |
| Third study: tasks and checkers, runner, scoring | `lab/families.py`, `lab/study3.py`, `lab/study3report.py` |
| Third study: raw replies and scores | `results/study3-batch.jsonl`, `results/study3-pilot.jsonl`, `results/study3-price.jsonl`, `results/study3-score-sonnet.txt`, `results/study3-score-opus.txt` (the scorer's output; `python3 lab/study3report.py score --model sonnet` and `score --model opus --drop snake` write them again) |
| OpenAI replication: the plan, written before its first call, with dated changes | `gpt-plan.md` |
| OpenAI replication: runner, and the read-only rescoring | `lab/gpt_study3.py`, `lab/gpt_rescore.py` |
| OpenAI replication: raw replies and scores | `results/gpt-pilot.jsonl`, `results/gpt-6.2-astra-pilot.jsonl`, `results/gpt-6.2-astra-batch.jsonl`, `results/gpt-6.2-astra-follow.jsonl`, `results/gpt-6.2-astra-score.txt`, `results/gpt-6.2-astra-follow-score.txt`, `results/gpt-6.2-astra-rescore.txt` |
