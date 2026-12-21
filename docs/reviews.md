# Reviews of the package (8, 9, 16 and 17 December 2026)

> The skill and its page were renamed from creativity engine to creativity booster on 9 December 2026, after round 3. Rounds 1 to 3 keep the names and paths in use when they were written (`skill/creativity-engine`, `engine/index.html`).

Six rounds, each by five reviewers. Every reviewer is a Claude subagent asked to review from one discipline's point of view. **They are simulated reviewers, not real people or real lab staff.** Each read the package independently, made no model calls and changed no files. Ratings are from 0 to 10, where 5 means "sound but limited, share privately" and 8 means "ready for public release as a research note".

| | Research | Skill |
|---|---|---|
| Round 1 (before the exclusion control, the cross-tests and the combined skill) | 5.4 | 5.8 |
| Round 2 (after them, with `research.md`) | 6.0 | 5.7 |
| Round 3 (9 December, after the control batches 21 and 22) | 6.0 | 5.0 |
| Round 4 (9 December, after the confirming batch and the run of the installed skill) | 6.4 | 5.4 |
| Round 5 (16 December, after the frozen-skill runs and the third study on new kinds of task) | 6.4 | 5.0 |
| Round 6 (17 December, after the third study's two follow-up runs and the fourth frozen skill text with its retest) | 6.5 | 5.5 |

## Contents

- Round 6
- Round 5
- Round 4
- Round 3
- Round 2
- Round 1

# Round 6 (17 December 2026)

Five reviewers in the same roles as round 5. Each was a separate reviewer, given the package without this file, told to ignore earlier ratings, and made no model calls. What was new for them: the two follow-up runs, A and B, to the third study, and the fourth frozen skill text with its 54-call retest, run as installed. Each re-ran the scorers and recomputed figures from the raw records. Every headline count, token, cost, refusal and bar figure they recomputed held, and the `.skill` file matched the frozen text (`97ae602f…`). What they found wrong was in the wording around the figures and in the skill's own text (below).

| Reviewer | Research | Skill |
|---|---|---|
| Evaluations scientist | 6.5 | 5.5 |
| Post-training and alignment researcher | 6.5 | 5.5 |
| Cognitive scientist | 6.5 | 5.5 |
| Statistician | 6.5 | 5.5 |
| Applied engineer | 6.5 | 5.5 |

Means: Research 6.5 (round 5: 6.4), Skill 5.5 (round 5: 5.0).

All five: write the research up as it is; the skill's text has fallen behind its own retest and should not be released publicly yet.

**What moved the ratings.** Research moved by 0.1. The reviewers checked the follow-ups' stopping rules, the scorers' outputs and the refusal counts, and all held; the follow-ups' readings ("not shown to add" for T3, "descriptive only" on Opus) were applied as planned. What kept it from rising: on Sonnet the one planned test is against the weakest baseline, and follow-up A could not show a gain because plain at effort `high` was already at 23 of 28; on Opus the comparison with thinking longer is still open, since follow-up B's two calls were both refused. Skill rose from 5.0 to 5.5 because the shipped text is now the text that was run: every one of the 54 records carries the frozen hash, and the retest counted tool calls, not what the replies say. Four of five bars were met. It stayed low because bar 2 failed on Sonnet, the new effort advice and three other changes were never run as installed, there was no shell and no control run at the same time, and the shipped text holds lines the retest contradicts.

**Agreed weaknesses** (raised by three or more).
- **The skill's new advice is untested as installed.** The effort advice, the rule that a level or raised effort is used and not both, and the instruction for a declined level 4 call were not run. The `xhigh` advice rests on two refused Opus calls, and the text recommends `xhigh` on Sonnet without saying that the one Sonnet `xhigh` call on a construction task was refused (all five).
- **With no level named, the skill still fails on Sonnet.** Bar 2 is 5 of 11 pooled, which is Opus 5 of 6 and Sonnet 0 of 5. Four of the five Sonnet replies say they skipped the drafts. As installed, the supported use is still "name the level, on Opus" (all five).
- **The frozen text carries stale statements of results,** several of them inside the instructions the model reads: the lines on no level named (47), level 4 (47 and 53), Sonnet's draft writers (133) and "has not been run" (222). The documents said one sentence was out of date; it is more (all five). See "Not applied".
- **Bars 4 and 5 have no control run at the same time.** The no-skill and `xhigh` figures come from a batch a week earlier on another text. The bars are absolute thresholds set by the person who made the changes. At a true rate of 0.875, passing 5 of 8 is nearly certain (statistician). So "met" shows that levels 3 and 4 still work on Opus, not that they beat raised effort (evaluations scientist, statistician, cognitive scientist, applied engineer).
- **Bar 3 cannot be put down to the text.** The Sonnet cells changed the text and dropped the cost cap together. Against the nearer comparison (third text, no cap, 4 of 8) the 8 of 8 gives Fisher's exact test p of about 0.08. Fetching the drafts also did not make Sonnet's replies more original (4 of 8, all on `graphs`) (evaluations scientist, post-training researcher, statistician, applied engineer).
- **On Sonnet the mechanisms are not shown to beat raised effort, and on Opus the question is open.** Follow-up A gave 23 of 28 against 23 of 28 (p = 1.00). Every one of its 5 misses is a refusal, and among the replies given beat the drafts at `high` was original in 23 of 23. The one-or-the-other rule is read from a ceiling-limited null result and applied to Opus too, where it was not run. On Opus, follow-up B was refused in both calls, so no plain arm near the mechanisms' tokens exists (evaluations scientist, post-training researcher, statistician, applied engineer).
- **Small samples.** Cells of 3 to 8 calls, Opus on 3 tasks in 2 families, bars set after seeing earlier runs. Pass and fail at these sizes is close to a coin flip (evaluations scientist, post-training researcher, statistician, applied engineer).

**Raised by one or two.**
- **The no-level-named prompts end "Give me more original ones", and no skill-off arm with that sentence was run** (evaluations scientist, cognitive scientist). Opus's 5 of 6 therefore cannot be credited to the skill alone. On open requests overlap with plain replies was 0% in all six fourth-text cells by the package's matcher, and the one line alone reached 0% in three of six cells of the earlier batch (cognitive scientist). Repeated answers across runs: "Foxing" in 2 of 3 Opus name replies, "thirty sealed envelopes" in all 3 Opus gift replies, "Reading Week" in 2 of 3 Sonnet replies. Sonnet broke the 8-word item limit in 2 of 3 gift replies.
- **No shell in any as-installed run.** The checker loop and the `claude -p` draft path never ran as installed. Opus asked a further subagent to write or run a program in 21 of 22 bound-task calls, none of which could run, which is more than the "up to 3" extra calls in the level 3 row (evaluations scientist, applied engineer). The fourth text's level-2 default on open requests was not scored for overlap, only for whether the skill was called (evaluations scientist).
- **Copying.** The cognitive scientist counted case values equal to one of the reply's own drafts (a value-level count, not word for word like round 5's): Sonnet beat the drafts 31 of 84 cases, level 4 36 of 84; Opus 16 of 33 and 12 of 27; 5 of 28 Sonnet beat-the-drafts replies and 5 of 28 level 4 replies equal a draft on every case. Where a draft already holds the best known value, repeating it is correct. Not re-checked by the author.
- **"Original" is often a known best, repeated.** On Sonnet `addchain` every original reply gives 11, 13, 14; on `worst` all 4 beat-the-drafts replies at `high` are the same; every original Opus `divchain` reply is the same step (77). The count measures quality against the model's default, possibly recall, not novelty and usefulness together. The word means different things in different parts of the package (bound tasks, the third study, open requests) and the headline tables put them side by side (cognitive scientist, post-training researcher).
- **Best of two effort-`high` Opus replies.** From the scorer's per-task rates, the chance that at least one of two is original averages 0.72, against 0.75 for beat the drafts and 0.67 for level 4, at about the same tokens (137,000 against 153,000). Not re-checked by the author (post-training researcher).
- **The drafts are 3 of the 8 plain replies that beat the drafts is scored against** in Part 4, which the second study avoided with a held-out pool. Plain at effort `high` is not affected (statistician).
- **Opus on `permutations`** went from 3 of 24 on the second text (both models, three levels) to 6 of 8 at named levels 3 and 4 on the fourth, and the documents discuss only Sonnet's result there (cognitive scientist).
- **Statements of results inside the skill may steer the model.** Line 47 tells the model that models ran level 2 with no level named; this may be part of why Sonnet keeps doing so. A hypothesis, not tested. A quarter of the file is statements of results, and the reviewers suggest moving them to `sources.md` (evaluations scientist, post-training researcher, applied engineer). Four Sonnet replies say outright that they skipped the draft step, and Sonnet started draft writers in 0 of 3 calls on the names request where the text calls for level 3 (post-training researcher).
- **Pre-specification cannot be checked from the records.** No record has a timestamp and plans are not hashed (statistician).
- **Other models and later updates.** Two models of one release, run over one month; the refusals that track length, the cost-citing and Sonnet's economy may change with any update (post-training researcher).
- **The same results are repeated in about six documents,** which keeps producing stale statements (evaluations scientist).
- **Literature.** Guilford's alternative-uses test, Boden's new-to-the-person against new-to-history, Nijstad's persistence and flexibility pathways, Beaty and Silvia on later ideas being more original, and work on homogenisation of model output are not named (cognitive scientist).
- **Cost and time figures.** Opus `xhigh` on `graphs` is given as $3.25 and "about 20 minutes"; the median of the four kept calls is $3.20 and per-task medians are 14 and 17 minutes (applied engineer).

**Errors found, and corrected after the round.** Each was checked against the files and corrected in the documents, not in the skill.
- **`skill/combined-draft/sources.md` header** said "Updated 8 December… last section added 16 December" and that the third study "changed nothing in the skill". It now gives the dates to 17 December and says the text was changed after the third study and its follow-ups (the fourth frozen text, seven changes). The `xhigh` refusals on construction tasks were given as Opus's only; the one Sonnet `xhigh` call on a construction task (`divchain`, the pricing step, about 183,000 output tokens) was refused too, and the row now says so. Its paragraph on the fourth text now names four untested changes and says other lines of the text are out of date.
- **"One sentence of the frozen text is out of date."** More than one is. `skillfrozen-plan.md` now has a paragraph after it, "Corrected after review round 6", listing lines 47, 53, 133 and 222, the "up to 3" extra calls at level 3 (line 42) and the effort advice (lines 107 to 109), each with the retest's figure: Opus started draft writers in 5 of 6 calls with no level named (Sonnet 0 of 5); level 4 on Opus 21 of 24 over the texts; 7 of 8 against 6 of 8 for levels 4 and 3 on this text; Sonnet 8 of 8 at level 3 with no cap; 21 of 22 Opus calls with a further subagent. One more level 3 reply had 3 claims not counted as true, all over the 25-symbol cap (26 or 27 symbols), so they are not called false. The same statement in `skill/combined-draft/sources.md` was changed to match.
- **Two medians for one cell.** `skillfrozen-plan.md` gave the third text's Opus no-level bound-task median as $0.92 in one place and $0.83 in another. Checked from `results/skilluse-fz3unnamed.jsonl`: $0.92 is over the 5 calls where the skill ran, $0.83 over all 6. The later passage in `skillfrozen-plan.md` and `research.md` now say which denominator each is. The earlier figure was not touched.
- **`README.md`:** Limits said only Opus was refused; it now adds Sonnet (5 of 28 calls in follow-up A, and the `xhigh` pricing call). The Reproduce commands now use `python3 -B`, so no cache files are written. The file table has a row for the skill's earlier frozen texts, and the text on the installed-skill records says that the raw streams in `results/skilluse/` are not packaged and that the bars can be checked from the `.jsonl` records.
- **`mechanisms.md`:** "original in 18 of 20 calls" now says what the 20 is (calls that completed) and gives 18 of 24 launched. A dated note under "Which to use" says that on Sonnet a plain request at effort `high` matched or beat the levels, and that `xhigh` is not a safe general rule since long calls on Opus (2 of 2 on construction tasks) and on Sonnet (one) were refused. The open question on the population loop at effort `high` on Sonnet is marked as run (follow-up A: 23 of 28 against 23 of 28, not shown to add). The header says the last sections cover the fourth text.
- **`all-mechanisms.md`:** the sentence that the skill says effort `high` alone gained little is reworded, since the skill's present text says that `high` gained a lot on the new tasks and little only on the two bound tasks.
- **How many changes were not tested.** The documents said three, and `skillfrozen-plan.md` said changes 4 to 7, which is four. All now say four and name them: the effort advice, the one-or-the-other rule, the declined level 4 instruction, and the note that picking the best of several plain answers is no longer listed as useless (`skillfrozen-plan.md`, `decision-log.md` in its retest entry, `research.md`, `README.md`, `mechanisms.md`, `all-mechanisms.md`, `skill/combined-draft/sources.md`).
- **Six or seven changes.** The "sounds good" of 17 December agreed to six changes in the draft. The seventh (a level or raised effort, not both) was added after follow-up A was scored and was put to the user in the retest's quote, which said the yes would freeze the draft "with all seven changes"; the user answered "Sure". `skillfrozen-plan.md` now says so. In `decision-log.md`, the stale "Skill draft" bullet (it said "Not yet frozen") now says the draft was frozen as the fourth text with seven changes, and the dated entry carries a bracket after "six instruction changes".
- **"T3" used twice in `study3-plan.md`.** A sentence at follow-up A's test says that it is a new test that reuses the label, that the first T3 (level 4 against plain on Opus) was withdrawn on 15 December and never run, and that the scorer's output calls this one T3.
- **`booster/index.html`:** the page described the installed-skill test with the third text's results only, and its list of tasks left out the third study's. It now lists the seven constructions and has a bullet on the fourth text's retest (54 calls, four of five bars met; with no level named Opus fetched drafts in 5 of 6 calls and Sonnet in 0 of 5; with level 3 named Sonnet fetched them in 8 of 8; Opus original in 7 of 8 at level 4 and 6 of 8 at level 3).
- **`research.md`**, "A second revision, and its retest": added that bar 3 against the nearer comparison (4 of 8, no cap) is suggestive only (Fisher p about 0.08), that bars 4 and 5 had no control run at the same time, and that the no-level-named prompts end with a sentence asking for more original answers and no skill-off arm with it was run. The top paragraph and the Contents now mention the fourth text's retest.
- **`decision-log.md`, "Where things stand":** the retest bullet said "one sentence" was out of date and listed three untested changes. It now lists the lines and says four, and the log has a dated entry for this round.

**Not applied.**
- **Stale and missing lines in the frozen skill text** (`SKILL.md` lines 47, 53, 133 and 222; lines 107 to 109 leave out that the one Sonnet `xhigh` call on a construction task was refused; line 42 "Extra calls: up to 3" against a fourth subagent in 21 of 22 Opus bound-task calls; and a quarter of the file being statements of results, which reviewers suggest moving to `sources.md`). The text is frozen, any edit gives a new text that has not been run, and changing it needs the user's word. Put to the user.
- **Analyses that need no model calls,** proposed for the Research rating: a count by program of case answers that repeat a shown draft's value (the cognitive scientist's own count above, not re-checked by the author); sorting each "original" reply into reaches a known best, new construction, or copy of a draft, with a diversity count; best of two effort-`high` Opus replies against beat the drafts and level 4 (post-training researcher's figure 0.72 against 0.75 and 0.67, not re-checked); re-scoring Part 4 against a plain pool that leaves out the arm's own drafts (statistician: the drafts are 3 of the 8 plain replies the arm is scored against); overlap and fit to limits for the retest's open requests; the unexplained rise of Opus on `permutations`. Not done in this round. Offered to the user as the next step for the Research rating.
- **New runs:** a retest with a shell and a control run at the same time; Sonnet's default with no level named; the effort advice as installed; a skill-off arm with the same "be original" sentence. Every batch needs a quote and the user's yes.
- **Raw streams in `results/skilluse/` are not packaged** (48 MB, they carry session identifiers and local paths). Claims that rest on them are marked as such instead.
- **Renaming the follow-up's test "T3":** a note was added instead (above), since the scorer's stored output carries the label.
- **Merging the result statements repeated across five documents into one source,** hashing plans into records (for any future run), the additions to the related-work section (Guilford, Boden, Nijstad, Beaty and Silvia, homogenisation), and moving the misplaced sentence in `research.md` that quotes fourth-text results inside the third-text section (review: research.md:325). Not done.
- **`reviews.md` reported missing from the package:** it was withheld from the reviewers on purpose, and is in the package.

**What the reviewers said to do next.** All five: write the research up as it is; further research experiments are not worth their cost now; for the skill, one small planned retest, and a text fix at the same freeze. What each proposed, and how far they said it would move their rating:
- **Evaluations scientist.** Research about +0.5: no new calls; fix the errors, merge the repeated results into one source, and run the cheap copying count. Skill about +0.5 to +1: take the statistics out of `SKILL.md` (especially the "models ran level 2" sentence), fix the stale lines, then one preregistered retest of about 8 calls a cell in a realistic install with a shell and no cap: Sonnet and Opus with no level named, level 3, a plain request at effort `high`, and a skill-off arm with the same sentence, with bars on originality.
- **Post-training researcher.** Research about +0.5: the best-of-two effort-`high` analysis on Opus, with no calls; a planned Opus comparison at matched tokens would give +0.5 to +1 and is not worth its cost now. Skill +0.5 to +1: make the draft step first and unconditional on Sonnet, fix the stale lines and the `xhigh`-on-Sonnet advice, rerun the 30-call level-not-named part and 8 Sonnet calls at level 3 with no cap, about $15 to $20.
- **Cognitive scientist.** Research about +0.5: the no-call reanalysis of every "original" reply, with the diversity and copying counts, and a write-up that frames "original" as better than the model's default. Skill +0.5 to +1: fix the three outdated lines, add Sonnet's refusal risk, make the Sonnet default path "name level 3 or raise the effort", freeze, and rerun Sonnet with no level named on the bound tasks plus one cell with effort set as advised, 15 to 25 calls.
- **Statistician.** Research +0.5 to +1: no calls; lead with the effort-matched null, re-score Part 4 against a held-out plain pool, fix the errors, hash the plans into records from now on. Skill +1 to +1.5: one small planned as-installed run, "no level named" against a plain request at effort `high` on the bound tasks and 2 or 3 construction tasks with a control run at the same time; or make Sonnet's default explicit, freeze, and retest bar 2 only.
- **Applied engineer.** Research: cleaning the stale and missing references is worth about +0.25 with no calls; a planned Opus comparison ($150 to $250) is worth +0.5 to +1 and is not worth it now. Skill +1 to +1.5, to about 6.5 to 7: move every statement of results out of `SKILL.md`, add one rule by model (on Opus name level 3 or 4, on Sonnet raise the effort), re-freeze, and run about 30 calls as installed with a shell, $30 to $45, mostly Opus.

# Round 5 (16 December 2026)

Five reviewers in the same roles, each given the package without this file, after the third study (new kinds of task, the task as the unit; the Sonnet part was 140 calls with one planned test, the Opus part 72 calls and descriptive only). Each re-ran the scorers and recomputed figures from the raw records. Every headline count, token, cost and refusal figure they recomputed held. What did not hold was how three results were worded: the sampling control, the T2 interval, and the rule for "original" (below).

| Reviewer | Research | Skill |
|---|---|---|
| Evaluations scientist | 6.5 | 5 |
| Post-training and alignment researcher | 6 | 5 |
| Cognitive scientist | 6.5 | 5 |
| Statistician | 6.5 | 5 |
| Applied engineer | 6.5 | 5 |

Means: Research 6.4 (round 4: 6.4), Skill 5.0 (round 4: 5.4).

All five: careful, reproducible work that reports its own negative results; the skill's text has fallen behind its evidence and should not be released until it matches the third study.

**What moved the ratings.** Research was flat although the third study answered round 4's three requests in part: new kinds of task, the task as the unit, and a compute control. The reviewers said the one planned test compares beat the drafts with plain at default effort, which wrote about an eighth of the tokens. On Sonnet, effort `high` did as well. Opus is 3 tasks with no plain arm matched on tokens. "Original" on these tasks mostly means reaching a known best that plain replies missed. Skill fell because its text was not changed after the third study and now disagrees with it: its line that effort `high` alone gained little; level 4 as the default for a better answer; and level 2, which the skill falls back to when no level is named, was the weakest Opus arm, with a third of its calls refused. The shipped text has still never been run.

**Agreed weaknesses** (four or five reviewers).
- **The planned test is against the weakest baseline.** Default plain is not the fair comparison. On Sonnet, effort `high` did as well as beat the drafts and level 4, so the test shows that more thinking helps, not that the instruction adds anything.
- **Opus is thin and unmatched.** Three tasks in two families, four replies a cell, no test, 8 of 36 mechanism calls refused after up to 34 minutes, and no plain arm in the mechanisms' token range (2.2 and 1.8 times effort `high`).
- **"Original" is a low bar and may be recall.** It is one case strictly better than every plain reply. Many originals reach a published best that plain replies missed (on Sonnet, all 8 `addchain` replies at effort `high` and beat the drafts give 11, 13 and 14; on Opus every original `divchain` reply is 77 against plain's 76), and the measure cannot tell recall from search.
- **The skill's text was not updated.** Stale or contradicted lines are listed under "Not applied".
- **The shipped skill was never run, and its default fails its own text.** With no level named it ran level 2 and started no draft writer (0 of 19 calls over two runs). Sonnet started its draft writers in 4 of 16 calls at levels 3 and 4. Only "Opus, level 4, named" is supported.

**Raised by one or two.**
- **Copying.** Answers copied word for word from a shown draft: 30 of 84 case answers for beat the drafts on Sonnet, 30 of 84 for level 4 on Sonnet, 11 of 33 and 12 of 27 on Opus. This is the cognitive scientist's count, not checked by the author. Fixation was measurable and not measured.
- **Refusals** carry the label `reasoning_extraction` and track reply length (post-training researcher). The author's check after the round, over the batch and the pricing step on both models: 0 of 110 calls under 20,000 output tokens logged a stop, 8 of 8 over 150,000 did. So part of the mechanisms' refusals may be length, and the result may not carry to other surfaces. A stop was also logged on 14 batch calls that went on to reply, which the documents had not mentioned (evaluations scientist, applied engineer).
- **Tokens match on Sonnet only on average**, not task by task, and no mechanism was run at effort `high` (post-training researcher).
- **Multiplicity** across about sixty arms, with uncorrected p-values reused as support (statistician). The one confirmation is also fragile: a single negative task would have failed it.
- **Cost figures in the skill** are per-task medians read as ranges (applied engineer).
- **Prompt wording.** The mechanism texts end "Reply with your final answer only" while the task says "You may reason first" (cognitive scientist).
- **No minimum improvement** was fixed for the continuous tasks (evaluations scientist). By that reviewer's check every original reply on those tasks also has a margin of at least 0.7% on some case.

**Errors found, and corrected after the round.** Each was checked against the records and corrected in the documents, not in the skill.
- **The sampling control was read against the wrong baseline.** The scorer's figure is the chance that an arm's reply beats the best of k plain replies, where one half means "as good as sampling". The documents compared it with a plain reply's own figure. Against one half: Sonnet effort `high` +0.25 (p = 0.016), beat the drafts +0.18 (p = 0.078, below one half on `worst`), level 4 +0.17 (p = 0.016); Opus beat the drafts +0.18, effort `high` +0.08, level 4 +0.03, keep going -0.18. "More plain samples do not explain the gains on either model" was withdrawn: it holds for beat the drafts only, and modestly. k is also capped at 7 while the token ratios run higher.
- **The T2 interval** "0.30 to 0.79" came from resampling 7 tasks and is too narrow. Inverting the exact test gives 0.19 to 0.88. p = 0.031 is the smallest value the test can give with one task at zero.
- **The rule for "original"** was misstated for the third study ("right on every case and..."). The plan and the code require one case with a right answer strictly better than every plain reply's. One Sonnet plain reply counts as original with one wrong case; under the stricter wording plain would be 6 of 56, not 7. No mechanism count changes.
- **"Levels 3 and 4 buy nothing over raising the effort"** on Sonnet is now "are not shown to buy anything" (interval for beat the drafts minus effort `high`, by inverting the exact test: -0.63 to +0.50), and the lack of any mechanism run at effort `high` is said.
- **"At the same output tokens"** on Sonnet now says the match is of means over tasks. Per task, effort `high` wrote 78,000 tokens on the two points-in-a-square tasks against 32,000 to 35,000 for beat the drafts with drafts, and 51,000 against 73,000 on `addchain`.
- **"Carries over to new kinds of task on both models"** now says: confirmed on Sonnet over tasks, though not in every family (0 of 4 on `worst`), and descriptive on Opus.
- **"More than twice the price"** on Opus was true of beat the drafts (2.25 times) and not of level 4 (1.85 times).
- **Refusals** are now named as `reasoning_extraction` stops, with the 12 calls on the reported tasks (5 Sonnet, 7 Opus) that logged one stop and still replied, and the link to reply length.
- **Stale or wrong lines.** The pilot count (3 of 12; 4 once two outstanding calls had replied). `study3-plan.md`'s status line, and "Nine tasks" for eight. README lines: four rounds; the Opus comparison with effort `high` did not hold for keep going; `decision-log.md` described as the second study's record only. "High effort gained little" in `skill/sources.md` and `all-mechanisms.md` is now qualified by the third study. The scorer's output files, cited but not packaged, are now packaged. `mechanisms.md`'s advice to use keep going for one call on Opus now carries the third study's result. `research.md` now says the skill's three test cases date from before the rename and the change of levels.

**Not applied.**
- **The skill's own text** (`skill/creativity-booster/SKILL.md`) is frozen and was not changed. The reviewers' points on it stand: line 104, "Effort "high" alone gained little"; level 4 as the default for a better answer (lines 47 and 53), where the third study found level 3 as good with fewer refusals on Opus; the "Rounds of work" row (line 31); no mention of the third study, or of refusals on Opus outside the section on prompts for another model; costs given as medians per task. Changing it is the owner's decision, and a changed text would need a rerun as installed.
- **The copying count and the count of original replies that reach a published best** were not added to `research.md` as results. They are recorded here as reviewers' findings.
- **No new run was made.** The reviewers' suggested runs, with what each said it would move:
  - (a) Beat the drafts at effort `high` on Sonnet's 7 tasks, about 28 calls, $20 to $30 (post-training researcher: Research to about 7 with the document fixes).
  - (b) A plain arm at matched tokens on Opus, effort `xhigh` on the 3 tasks, 12 to 24 calls, about $40 to $80 (cognitive scientist, applied engineer: +0.5).
  - (c) A planned Opus comparison on 7 or 8 tasks, $150 to $250 (evaluations scientist, statistician: +0.5 to +1).
  - (d) For the skill: rewrite its text to match the third study, freeze it and rerun the 54-call retest as installed (all five: about +0.5 for the rewrite alone, +1 to +1.5 with the rerun; the statistician: until the shipped text itself has been run, the Skill rating cannot pass about 6).
  - All five said that beyond at most one such run, more experiments are not worth their cost. Two (evaluations scientist, statistician) put +0.5 to +1 on the research from rewriting the conclusions alone, with no model call; that rewriting is what the corrections above did.

# Round 4 (9 December 2026, evening)

Five reviewers in the same roles, each given the package without this file, after the confirming batch on two new tasks, the run of the installed skill inside Claude Code, and the rename to creativity booster. Each re-ran the scorers and recomputed tests. Every headline figure they checked held, except one that was given without rounding removed (below).

| Reviewer | Research | Skill |
|---|---|---|
| Evaluations scientist | 6.5 | 5.5 |
| Post-training and alignment researcher | 6.5 | 5.5 |
| Cognitive scientist | 6 | 5 |
| Statistician | 6.5 | 5.5 |
| Applied engineer | 6.5 | 5.5 |

All five: honest, reproducible, program-scored work with one real but narrow confirmation planned in advance; the skill as shipped is thinly tested.

**What moved the ratings up.** The confirming batch followed its plan exactly (416 records, no reruns, the draft rotation in 80 of 80 calls), and its unflattering per-task results are reported. The installed skill was run against no skill, with trigger prompts.

**Agreed weaknesses** (four or five reviewers).
- **Two tasks, and the task is the real unit.** Three of the four confirmed claims rest on graphs alone. Replies share one pool of 24 plain replies, and 14 of Sonnet's 17 originals are the same edge bound, so tests on replies overstate how general the result is. The effects also shrank from the first tasks (beat the drafts on Opus 18 of 18 to 22 of 40; keep going 20 of 24 to 13 of 40).
- **Compute is still not separated from the instruction.** No arm matched on tokens. Plain at maximum effort matched the best mechanism on the old tasks and was not in the confirming batch. Keep going wrote twice what plain at high effort wrote where it worked. In use, Opus at level 3 wrote 33,000 tokens against 2,000.
- **The shipped skill text matches no tested version.** The level 3 step was reworded twice during the run, and the evidence lines were added after it. Opus's 6 of 6 ran on wording that was later changed and was not run again.
- **Most of the skill was never run as installed:** levels 1 and 4, the checker loop and "answers already given"; the level the skill picks when started unasked was not scored; there was no shell, unlike a real install.
- **"Original" is a low, yes-or-no bar** (any gain on one case), with no size in the headline tables. On open requests the only measure is shared words with plain replies, which any departure satisfies, and there the skill is not shown to beat one sentence at six to seven times the cost.
- **The cells are not independent.** Ten cells are five requests on two models (smallest possible p = 0.0625); in the skill-in-use batch six cells are three requests (3 of 3 gives p = 0.25).
- **Trigger prompts** are clear-cut, written by the author of the description, and run once each (10 of 10 has a 95% lower bound of 69%).

**Raised by one or two.**
- The plans' timing is self-reported: there is no version control or timestamp to show they were not changed (statistician).
- The one set of fit data, the panel in batch 21c, flagged mechanism lists for a non-fitting item three to four times as often as plain ones; it was set aside after being seen and is not in `research.md` (cognitive scientist). the user's standing decision is that model panels are not evidence for open requests.
- Sonnet's originals on graphs are a bound Opus gives by default: a less common answer retrieved, not a new one (cognitive scientist).
- README and the page led with the 33 of 36 from picked drafts, not the confirming 39 of 80 (three reviewers).

**Errors found, and corrected after the round.**
- Sonnet's result for the skill's keep-going text was given as 2 of 12 in `research.md`, `README.md` and `SKILL.md`; with rounding removed it is 1 of 12. Both are now given.
- `mechanisms.md` called keep going "level 1" in two places (it is level 2) and did not mention the confirming batch; corrected, with a note at its top.
- Both plans still said "Status: not run"; the status lines now say they were run, and quote what they said before.
- `README.md` gave `research.md` as about 170 lines (250), and gave the held-out figure only without rounding removed (22 of 24; 21 with).
- README's table and the page's level 3 note now give the confirming figures beside the first ones.
- `research.md` now says that Opus started a fourth, checking subagent in every level 3 call; the scorer's label was "draft subagents" and is now "subagents started".
- Six session identifiers and the project folder's name were in the skill-in-use records; removed.

**Not applied.** Everything that needs new runs: more tasks of other kinds with the task as the unit, a token-matched plain arm, a graded measure of how much better an answer is, a frozen skill text run again as installed at every level with a shell and with the level unnamed, and trigger prompts written by someone else with repeats. The skill's test results under `skill/test-results/` are from the earlier name and an earlier version of the levels, and are left as they were.

# Round 3 (9 December 2026)

Five reviewers in the same roles, each given the package without this file, after batches 21 and 22 (the one-line control, the skill's own wordings on scored tasks, separate drafts) and after quality on open requests was declared out of scope. Each re-ran the scorers; every headline figure they recomputed held.

| Reviewer | Research | Skill |
|---|---|---|
| Evaluations scientist | 6 | 5 |
| Post-training and alignment researcher | 6 | 5 |
| Cognitive scientist | 6 | 5 |
| Statistician | 6 | 5 |
| Applied engineer | 6 | 5 |

All five: a candid, reproducible preliminary note; not a validated skill.

**Why the skill's score fell.** The one-line control showed that the skill's level 1 for open requests is not shown to do more than a twelve-word instruction, and the skill still presents that level as strong. Four of five said to make the one line level 1 for open requests unless the critic beats it.

**Agreed weaknesses.**
- No compute-matched control. The plain prompt at maximum effort equals the best mechanism on bound tasks (Opus 8 of 8, Sonnet 10 of 12).
- The skill in use is barely tested: three cases, one run each, against its previous version, with no no-skill baseline and no trigger tests.
- Taste is accepted as a reason to drop preference, not fit. Whether an answer meets a request's stated limits is checkable by program and was not checked. The panel was set aside after its figures were seen.
- Level 2 names "high" effort, but the evidence is for maximum effort (plain at high: 3 of 12 and 3 of 24).
- On bound tasks the drafts were the three best verified plain answers chosen by the scorer, and one draft set served each task and model; the skill uses unselected drafts.
- The sign tests treat ten request-and-model cells as independent; with the five requests as the unit, 5 of 5 gives p = 0.0625. "Matched" claims are underpowered nulls.
- No confirming batch on new tasks, planned in advance.

**Applied after round 3:** stale lines corrected in `README.md`, `skill/sources.md` and `SKILL.md` (the "do not bother" list contradicted the one-line recommendation); the plain row of the controls table; the repetition comparison marked as three replies against six; the panel's timing stated. **Not applied:** the points above that need new runs or a change to the skill's levels.

# Round 2 (8 December 2026, evening)

The reviewers read the package with `research.md`, the combined skill and the first study's files. All five re-ran the scorers on the raw replies.

## Ratings (0 to 10)

| Reviewer's discipline | Research | Skill | Recommendation |
|---|---|---|---|
| Frontier-lab evaluations scientist | 6 | 5.5 | Share privately now; publicly as a preliminary note with an experimental skill once the no-cost fixes are in; as a research note after blind judging of quality and fit |
| Frontier-lab post-training and alignment researcher | 6 | 6 | The same, and an instruction-only control on open requests before calling it a research note |
| Cognitive scientist of creativity | 6 | 6 | The same, after blind appropriateness ratings of the open-request replies |
| Statistician and methodologist | 6 | 5 | Not yet public; a preliminary note once the rounded Sonnet figures replace the headline ones and the mismatches are fixed |
| Applied AI engineer and product lead | 6 | 6 | Not yet; a preliminary note once the package is scrubbed and the rounding re-score is applied |
| **Mean** | **6.0** | **5.7** | |

## What all five agreed on

**Strengths:**
- Nearly every headline figure reproduces from the raw replies with the package's own scorers.
- The exclusion control changed a conclusion and the package says so. "Beat, never only differ" rests on data (18 wrong of 40).
- The split between a different answer and a better one holds from both sides.
- Limits, failures and unmet requests are stated plainly. `research.md` covers both studies at the right length.

**Main weaknesses:**
1. **Sonnet's keep-going and checker results are mostly rounding.** All five re-ran the round 1 re-score: keep going falls from 9 of 24 to 4 of 24, the checker loop from 7 of 12 to 4 of 12, the low-effort result from 8 of 12 to 2 of 12, and the held-out figure from 22 to 21 of 24. Opus and beat the drafts do not change.
2. **Nothing shows the different answers are good.** The open-request measure is shared words with plain replies. Chained replies drift ("Wet Umbrella Stacks", "Tenure Track Moths"), and score best for it.
3. **On Sonnet the critic never ran on open requests.** Every Sonnet call there used no thinking and replied at plain length, so the effect is an instruction's, with no "be unusual" control to compare it with.
4. **The skill ships wordings that were not tested.** The general keep-going text (final answer only) never ran on a scored task; level 2 with the critic and level 4 with the general texts did not run at all.
5. **The skill's own tests are thin:** one run per cell, new version against old, requirements that check the skill was followed and not that answers were better, no should-not-trigger cases.

## Points raised by one or two reviewers

- **Tests and wording.** The sign-test p-values were one-sided and unlabelled, and "p = 0.75" fitted neither kind. "Level with beat the drafts" rested on 9 cells with the critic worse in 6 (statistician, evaluations scientist).
- **Compute.** Beat the drafts is not compute-matched either: Opus wrote a median of about 19,000 output tokens on tic-tac-toe against 2,000 for plain (post-training researcher).
- **Level 2.** The skill says "high", where plain at high effort gave 3 of 12 and 3 of 24; the strong evidence is at maximum effort (post-training researcher).
- **"Beyond known"** rests on lists of 2 to 6 answers written by Claude; "caesious" and "pirouette" are not rare words (cognitive scientist).
- **Model-relative originality.** In the skill's tests a third model's plain drafts opened with "Marginalia", which the critic text gave Sonnet as its unexpected name (cognitive scientist).
- **Matching rule.** The log named exact matching as the main rule, and the headlines use the looser one (evaluations scientist).
- **Stale counts** for seven weaker arms in `mechanisms.md`, scored against an earlier pool of 12 (statistician, evaluations scientist).
- **Repository readiness** (applied engineer): no licence; a temporary path with a user name in this file; session identifiers in `results/`; a first name and plan details in `decision-log.md`; a placeholder model name in the skill's test summary; two cross-test commands need pyyaml.
- **Triggering.** The description fires on "more options", strategies and designs, which were not tested (applied engineer).

## What was done after round 2

| Point | Status |
|---|---|
| Rounding | Sonnet's figures are given both ways in `README.md`, `research.md`, `mechanisms.md` and `skill/sources.md`; the claims "adds beyond length on Sonnet" and "passes p < 0.002 on both models" are withdrawn; the skill's table says "little on Sonnet"; `lab/robust.py` reproduces the re-score |
| Sign tests | Two-sided and scripted (`lab/opencells.py`); "level with" replaced by "no difference detected"; the reply-level p < 0.0001 removed |
| Sonnet without thinking, chains drifting, the matching rule, the compute gap, short known-answer lists | Stated in `research.md`. The skill gained a fit check for chains and a section on how far the testing goes |
| Untested wordings | Named in the skill and in `skill/sources.md` |
| Stale counts, refusals in denominators, mismatches between documents | Corrected |
| Session identifiers, the temporary path, the placeholder model name, a crash in `lab/openlist.py score` | Removed or fixed |
| All mechanisms tested, and why five were chosen | Added as `all-mechanisms.md` |
| Blind judging of quality and fit; a "be unusual" control; a compute-matched control; separate drafts per reply; a confirming batch; trigger tests | **Not done.** Each needs model calls or human raters |

# Round 1 (8 December 2026, morning)

Five reviewers, each a Claude subagent asked to review from one discipline's point of view. **They are simulated reviewers, not real people or real lab staff.** Each read `package/` independently, without seeing the others' views. No reviewer made model calls or changed files. Two recomputed figures from the raw results, and the headline numbers reproduced.

## Ratings (0 to 10)

| Reviewer's discipline | Research | Skill | Recommendation |
|---|---|---|---|
| Frontier-lab evaluations scientist | 5 | 5 | Share privately now, as a negative-results and replication note; publicly after open-list baselines and a quality judge |
| Frontier-lab post-training and alignment researcher | 5 | 6 | Share privately now, as a technical note plus the skill; publicly after an exclusion control and a quality judgment |
| Cognitive scientist of creativity | 6 | 6 | Share privately now, as a methods and negative-results note; publicly after human-rated appropriateness and an exclusion control, with "original" relabelled |
| Statistician and methodologist | 5 | 6 | Share privately now, as a pilot; publicly only as "preliminary findings", with the reanalyses up front and the skill labelled experimental |
| Applied AI engineer and product lead | 6 | 6 | Share privately now, as the skill plus `mechanisms.md`; publicly once quality on open tasks is measured, and not as a broadly triggering skill |
| **Mean** | **5.4** | **5.8** | |

## What all five agreed on

**Strengths:**
- Correctness is checked by a program, and wrong answers are counted alongside original ones.
- The held-out test (22 of 24 against 4 of 48) and the spending controls answer the obvious objections.
- Negative results, refusals and limits are reported plainly. The finding that "think differently" prompts do little is useful in itself.
- SKILL.md is clear and candid. Its fallbacks are sensible, and its pipeline guidance is unusually practical.

**Main weaknesses:**
1. **The open-list result (batch 18) is close to built in.** Plain replies are nearly identical, so the 3 shown drafts are almost the whole plain pool, and "beat these" works as "avoid these words".
   - No control asks only "give items different from these".
   - Quality and fit are unmeasured.
   - The p < 0.0001 treats 30 replies as independent, but each cell's 6 replies shared one set of drafts. The statistician's sign test over the 10 request-and-model cells gives about p = 0.001.
   - Some new items are stock or word-level dodges, such as "Bean There, Read That" and "flashlight-free LED clip-on safety light".
2. **The skill's "What not to spend effort on" list overreaches.** Those techniques failed only on the bound tasks, never on open requests, where some (for example idea-diversity prompts in Meincke, Mollick and Terwiesch, 2024) are reported to help. Soften the list to "did little on checkable tasks".
3. **The skill has never been run end to end.** The three evals have no recorded results, there are no should-not-trigger cases, and there is no with-and-without comparison.
4. **The fallback is weak.** Level 3 needs subagents or a shell. In plain chat the skill falls back to level 1, which barely moved open requests. Reviewers suggest testing a level 3 that works in chat, using the user's rejected answers or the model's earlier reply as drafts.
5. **The mechanisms are known ideas:** beat-the-drafts resembles OPRO and FunSearch, keep going resembles Self-Refine, and the checker loop resembles Reflexion and self-debugging. The package needs a related-work section. What is new is the controlled measurement on Claude, plus the contrast with design fixation: shown examples make people copy, but make these models diverge when asked to beat them.

## Points raised by one reviewer, worth checking

- **The statistician says rounding inflates Sonnet's results** (confirmed in round 2; see `lab/robust.py`). Re-scored with the plain pool also rounded down to whole numbers, Sonnet's results change:
  - keep going with long shot falls from 9/24 to 4/24 (p ≈ 0.01, so it fails the p < 0.002 claim, and is level with plain at high effort);
  - checker plus keep going falls from 7/12 to 4/12;
  - the low-effort keep going result falls from 8/12 to 2/12, which undercuts "the text adds beyond length on Sonnet".

  Opus and the population loop are unchanged.
- **On open lists, most of the drop is avoiding the shown items** (statistician). On common items that were not in the drafts, Opus beat-the-drafts still hit 13%, against 21% for plain; Sonnet hit 4% against 27%.
- **Refusals are left out of denominators:** "Opus 4 of 4" on constructions is 4 of 6 counting refusals (statistician).
- **Compute is not matched:** plain at high effort wrote about 3,000 to 3,500 tokens, against 12,000 to 13,600 for keep going, so keep going on Opus may be a point on the compute curve rather than a prompt effect (post-training researcher, statistician).
- **"Original" means "beats or leaves the model's own default",** not originality as creativity research means it (rare among people, and appropriate). New habits form too: "Cramming Season" and "Thesis & Crema" repeat across Sonnet's beat-the-drafts replies (cognitive scientist).
- **Over-triggering:** the broad description, with level 3 as the default whenever drafts can be had, means the skill may quietly start 3 subagents on ordinary brainstorming (applied engineer). Suggested fixes: run level 3 only on an explicit complaint or a named level, and otherwise run level 1 and offer level 3 in one line. Also add a fit gate: replace a draft item only if a reader would prefer the new one.
- **The engine page and SKILL.md disagree on level 4:** `engine/index.html` runs level 4 at high effort, SKILL.md does not (applied engineer).
- **The reasoning_extraction refusals on harmless maths** could be reported to the safeguards team as false positives (post-training researcher).

## Most-requested next steps

1. **Open lists, again:** an exclusion-only control ("give items different from these"), a "be unusual" control, an independent set of drafts for each reply, and blind pairwise judging of quality and fit (people or a model panel) against plain and best-of-N.
2. **Run the skill end to end:** the evals with and without the skill on both models, plus should-not-trigger cases.
3. **Reanalysis:** a rounding-robust or width-threshold originality as the main measure, refusals counted in denominators, and a token-matched compute control.
4. **Related work** on OPRO, FunSearch and AlphaEvolve, Self-Refine, Reflexion and design fixation.
5. **One confirmatory batch** of the three winning mechanisms on 2 or 3 new checkable tasks, planned in advance.
