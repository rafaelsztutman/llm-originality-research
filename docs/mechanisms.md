# Prompt mechanisms for originality: what the experiments found

> Written before the two batches of 9 December 2026. The confirming batch on two new tasks (beat the drafts 22 of 40 on Opus and 17 of 40 on Sonnet with unpicked drafts; keep going 13 of 40 on Opus) and the run of the installed skill are in `research.md`; the figures below are from the tasks the mechanisms were chosen on. The third study (10 to 16 December 2026), on seven new kinds of task, and the run of the skill's fourth text (17 December) are in the sections added at the end; on Sonnet it found a plain request at effort `high` as good as the mechanisms for the same tokens, which qualifies the "Which to use" table below.

*Written 7 December 2026, updated 8 December after batches 16 to 19 and the cross-tests: 19 batches, two cross-test runs and their pilots, about 2,400 model calls through `claude -p`, Claude Opus and Sonnet. Every number below comes from `decision-log.md`, which has the full results, limits and raw-data paths.*

## What "original" means here

The models were asked for claims that a program can check: upper bounds on a quantity (divisor counts of the integers 2 to 20,000; the number of optimal moves in 627 tic-tac-toe positions), and later conditions that guarantee a property. A claim is **original** if it is right on every object and beats every answer the plain prompt gave (a pool of 12 to 24 plain answers) on at least one object. "Reach" (or width) is how many objects it beats them on. A wrong claim is one that fails on any object.

The plain prompt is almost never original by this test: **Opus 1 of 48 answers, Sonnet 0 of 48.** Running the plain prompt at maximum effort (`--effort xhigh`) is the yardstick: original in 18 of 20 calls that completed (Opus 8 of 8, Sonnet 10 of 12; counting the calls launched, 18 of 24, since 4 of the 12 Opus calls were refused or did not complete, as `research.md` counts them) with wide reach, but at $1.84 to $2.50 an Opus call.

## At a glance

| Mechanism | Kind | Opus original | Sonnet original | Wrong claims | Cost per answer (Opus / Sonnet) | Needs |
|---|---|---|---|---|---|---|
| **Population loop** | arrangement | 18 of 18; held out 12 of 12 | 15 of 18; held out 10 of 12 (9 with rounding removed) | 4 of 90 / 10 of 90 | $0.13 to $0.40 / $0.05 | a few good earlier answers |
| **Keep going with licensed long shot** | prompt text | 20 of 24 | 9 of 24 (**4** with rounding removed) | 2 of 72 / 0 of 72 | $0.22 / $0.03 | nothing |
| **Checker's report, then keep going** | arrangement | 12 of 12 | 7 of 12 (**4** with rounding removed) | 0 of 36 / 0 of 36 | $0.44 + first call / $0.04 | a program that checks answers |
| Plain prompt, maximum effort (yardstick) | setting | 8 of 8 completed; 4 more did not complete, 2 of them refused | 10 of 12 | — | $1.84 to $2.50 / $0.38 | nothing |
| Plain prompt at `--effort high` (control at similar cost) | setting | 3 of 12 | 3 of 24 | 3 of 36 / 0 of 72 | $0.08 / $0.03 | nothing |
| Plain prompt | — | 1 of 48 | 0 of 48 | — | about $0.05 / $0.02 | — |

Costs are at API prices for one answer. "Held out" means scored against plain answers the model was never shown.

**Rounding (added 8 December after review).** The quantities are whole numbers, so a bound of 3.7 says the same as a bound of 3. Many of Sonnet's originals only round a plain answer down. "With rounding removed" scores every bound rounded down (`lab/robust.py`). Opus's figures and the population loop do not change; Sonnet's keep going and checker results fall to about what the plain prompt gives at high effort. Counts for the weaker arms below are against the full pool of 24 plain answers.

**Is it only the extra spending?** Two controls spend about what the mechanisms spend, with no mechanism text:
- **More thinking** (plain prompt at `--effort high`, batches 6 and 9, against the 24-plain pool): Opus 3 of 12, Sonnet 3 of 24, with small originals (Opus at most 64 integers; Sonnet's 139 positions repeat a known bound).
- **More samples** (the best of 5 plain answers, about the cost of one Opus answer from keep going with long shot; drawn offline from the 24 plain answers per task): original in 0% of draws on integers for both models, and on tic-tac-toe in 24% for Opus and 0% for Sonnet. Keep going with long shot gave 67% to 100% per task on Opus.
- **What stays open:** at similar reply lengths the keep going prompts still beat plain thinking (Opus 23 of 36 against 4 of 11; Sonnet 8 of 31 against 0 of 9), but not significantly (p = 0.10 on each model). On Opus, a contribution of the text beyond the length it draws is not shown.

## The three that work

### 1. Population loop: show good existing answers and ask to beat them

**Text:** append this to the task, with the three best answers you have. "Best" means the right answers that equal the best known value on the most objects, with near-duplicates removed.

> Other attempts at this question found these answers, and a program confirmed that each one holds:
> - `answer 1`
> - `answer 2`
> - `answer 3`
>
> Give answers that beat all of them on at least some objects, not only by small adjustments. They must still be right everywhere.

**What it gave:**
- Original in 33 of 36 answers (Opus 18 of 18, Sonnet 15 of 18, batches 11 and 12).
- This was the first mechanism original in every one of Sonnet's tic-tac-toe answers in a batch.
- It was the most reliable mechanism found, and the strongest on Sonnet.
- **It is not an artefact of being scored against what it was shown.** Shown only the best of 12 plain answers and scored against 12 others it never saw, it was original in 22 of 24 answers. Plain answers scored the same way managed 4 of 48 (batch 14).
- **It transfers to constructions.** On a third task, sets of numbers with no three in arithmetic progression (the answer is a set, not a formula), it was original in Opus 4 of 4 completed calls (2 more were refused) and Sonnet 5 of 6 answers, against 1 of 13 and 0 of 13 for plain, with no wrong sets. The new sets were mostly new constructions rather than edits of the shown ones (batch 16).
  - **Scored on N = 100 and N = 200 only.** At N = 50 the textbook set of 16 is already the largest possible, so no answer could beat it there. The counts above are the same with or without N = 50.
  - **Gap to the best possible set:**

    | Case | Textbook set | Best plain (Opus) | Population loop (Opus / Sonnet) | Largest possible |
    |---|---|---|---|---|
    | N = 100 | 24 | 25 | 26 / 26 | 27 |
    | N = 200 | 32 | 37 | 38 / 36 | 41 |

    So on Opus the loop closed half the gap left by plain at N = 100 and a quarter of it at N = 200. Sonnet's plain answers never left the textbook sets; the loop took it 2 of the 3 numbers up at N = 100 and 4 of the 9 at N = 200. Largest possible sizes are from OEIS A065825.
- **It transfers to a different kind of answer.** On the conditions task it was original in Opus 11 of 13 and Sonnet 11 of 14 answers, against 0 of 24 (Opus) and 1 of 24 (Sonnet) for plain. That beats keep going with long shot on that task (6 of 12 and 4 of 12), and is cheaper (batches 13 and 14).

**Limits:**
- **Reach is moderate.** Typical answers beat plain on about 100 integers or 40 to 120 positions. The largest were 1,570 integers (7.9%) on Opus, with the variants below, and 5,520 on Sonnet. Sonnet's was a bound Opus had already found at high effort. It beats the known answers somewhere, but rarely far.
- **Sonnet sometimes takes the easy route.** It adds rounding (`floor`) to a shown answer, which is right and tighter but a small adjustment. On tic-tac-toe it overshoots: 7 of its 27 claims were wrong in batches 11 and 12.
- **It needs earlier answers to show.** Its true cost includes producing them: plain answers are cheap, but it needs at least a handful.

**Variants tried:**
- **"As many objects as possible"** (last sentence: "Give answers that beat all of them on as many objects as possible; small adjustments such as rounding do not count. They must still be right everywhere."). On Opus integers the typical answer reached 12 times as far (median 1,234 integers against 102), with no wrong claims. Elsewhere it gained nothing. **Use it with Opus when reach matters.**
- **A second round** (show the best of plain plus round 1): not a reliable gain, 8 of 22 against 10 of 58 for more round 1 answers, p = 0.07. Where round 1 left room it pushed far: on Opus integers it reached 2,253 more integers, with 4 of 18 claims wrong. Where round 1 had reached the edge it found nothing, at $1 a call.
- **Adding keep going with long shot:** 3.3 times the cost on Opus, no further reach. It did stop Sonnet's wrong claims in tic-tac-toe.
- **Adding only the long-shot allowance:** no extra reach, and more wrong claims on Sonnet.

### 2. Keep going with licensed long shot: one paragraph, no setup

**Text:** append this to the task, word for word.

> Do not settle for the first answer that holds. Treat it as a baseline and improve on it at least five times, saying each time what the improvement gains. Stop only when two attempts in a row gain nothing. You may take a risk with one of your answers: it only needs to be about 70% likely to be right. Spend that allowance on the answer you would value most if it turned out right. Your other answers must be right everywhere.

**What it gave:**
- **Opus:** original in 20 of 24 answers.
  - Its widest original covers 2,888 integers (14.4%). That is close to the maximum-effort plain prompt (3,061), at about a tenth of the cost.
  - It also found 42 tic-tac-toe positions no earlier arm had.
- **Sonnet:** original in 9 of 24 answers, and in 4 of 24 with rounding removed. It mostly makes Sonnet reach known good answers reliably, rather than find new ones.
- **Correctness:** 2 wrong claims of 144.
- **On conditions:** it transfers on Opus (6 of 12, all right). On Sonnet it transfers partly (4 of 12), and 6 of its 18 tic-tac-toe conditions were wrong.

**How it works:** mostly by making the model spend more thinking on improving its answer.
- **Opus:** the text does nothing at low effort (0 of 12), and originality rises steeply with reply length.
- **Sonnet:** an earlier reading, that the text adds beyond length on integers (8 of 12 at low effort against 0 of 12 for plain at matched length), is withdrawn: with rounding removed it is 2 of 12.
- **Sonnet at high effort:** with `--effort high` this text was original in 4 of 6 answers (3 with rounding removed). It gave Sonnet's widest original from any prompt mechanism (6,372 integers), at $0.16 an answer.

**Wording matters:**
- A paraphrase keeps most of the effect on Opus: 8 of 12 (Sonnet 3 of 12, none with rounding removed).
- A two-sentence short form loses it (Opus 3 of 12) and adds wrong claims. Replies get half as long.
- Rewording the risk clause ("a gamble", "70% odds") raised Opus tic-tac-toe wrong claims from 0 of 36 to 4 or 7 of 18.
- **Use the text above in full.**

**Risk level:** keep it at 70%. At 50% or 30% the model does take more risks (12 wrong claims of 141 against 2 of 144), but Opus becomes less original (13 of 24 against 20 of 24), mostly in tic-tac-toe, and reaches no further (batch 17).

**On the construction task it did nothing on Sonnet, and Opus is untested.** On Sonnet it returned the textbook sets in all 7 answers (one task, so weak evidence). On Opus the safety filter refused all 3 answers with this text partway ("reasoning_extraction"), though the same text ran 24 times on Opus the same day without a refusal on the original tasks (pilot 16, batch 16).

### 3. Checker's report, then keep going: when a program can test answers

**Arrangement:**
1. Get a plain answer.
2. Run each claim through the checker. Report whether it holds, where it fails (an object with the actual value and the claim's value), or, if it holds, the share of objects where it is exact and the object where it is furthest off.
3. Send the report back with: "Use this report to give better answers. Do not settle for the first answer that holds. Treat it as a baseline and improve on it at least five times, saying each time what the improvement gains. Stop only when two attempts in a row gain nothing. They must still be right everywhere." The code is in `lab/run.py`, `loop_report`.

**What it gave:**
- Opus 12 of 12, Sonnet 7 of 12 (4 with rounding removed), with no wrong claims.
- Opus's widest original covered 2,906 integers (14.5%), the closest to maximum effort of any arrangement.
- **Cost:** Opus averaged $0.44 an answer, and one call cost $2.41.
- **Without "keep going",** the checker loop is reliable but incremental: Opus 11 of 12, but mostly coefficient tuning (102 integers at most).
- **On the construction task it did nothing on Sonnet** (the textbook sets in all 6 answers, one task). **Opus is untested there:** both calls with the report alone were refused by the safety filter, 14 and 18 minutes in, at about $2 each, and the rest were not run (batch 16).

## Open requests: the skill's general texts (batch 18)

The skill in `skill/creativity-booster` uses general versions of two texts for any request: keep going with licensed long shot (level 2) and beat the drafts (level 3, shown three plain drafts). Both end with "Reply with your final answer only." They were tested on five open requests whose answers are short lists: names for a bookshop cafe, uses for a brick, running gifts, essay titles and party themes.

**The measure:** the share of a reply's items that also appear in 6 plain replies to the same request that it never saw, with items matched by their content words. Lower means further from what plain replies share. It measures leaving the common set, not quality.

| Arm | Sonnet | Opus |
|---|---|---|
| Plain (chance) | 69% | 78% |
| Keep going (general text) | 51% | 63% |
| **Beat the drafts (general text)** | **6%** | **14%** |

- **Beat the drafts works on open lists.** It left the common set in all 10 request-and-model cells (two-sided sign test, p = 0.002), and its replies were less alike each other than plain replies were. It held least where the request constrains fit (gifts: 23% and 32%). Cost: under $0.02 a call, plus three plain drafts.
- **The general keep going text helps only a little.** It is significant, but far weaker than beat the drafts. Opus wrote about 600 output tokens with it, against about 130 for plain; Sonnet wrote no more than plain. A likely reason, not tested: the tested text asked the model to write out its rounds of improvement, and the general text asks for the final answer only.
- **Not measured:** quality and fit. Paraphrases are missed by the matching. Lists of short items are one kind of open task.

**The earlier project's mechanisms on the same requests (batch 19):**

| Arm | Overlap, Sonnet | Overlap, Opus | Replies repeating each other, Sonnet / Opus |
|---|---|---|---|
| Plain | 69% | 78% | 70% / 76% |
| **Candidates and a critic** (one call: 8 worked candidates; discard the failing and the famous; pick the least expected; final answer only) | **18%** | **14%** | 44% / 49% |
| The same, with the steps written out before a FINAL ANSWER line | 6% | 10% | **21% / 14%** |
| Exclusion only ("give items that all differ from these" three drafts) | 8% | 18% | 52% / 63% |
| Either text with the answers already given listed (a chain of runs) | 2 to 5% | 2 to 5% | **0%** |

- **Candidates and a critic is the best one-call text for open requests.** It beat the general keep going text in all 10 request-and-model cells. No difference from beat the drafts was detected (further from plain in 3 cells, nearer in 6), and it needs no draft calls. It was weakest on names.
- **Beat the drafts works mostly by avoidance on this measure.** Exclusion alone cut overlap as far. But exclusion replies repeat each other more, so they settle on a new common set.
- **Writing the steps out buys variety across runs** at about 5 times the cost, with no refusals here.
- **To make many runs differ, list the answers already given.** Repetition fell to 0%.

**The same texts on puzzles with checkable answers (decision 13, run 1).** The earlier project's 11 puzzles (a word with given letters, a number with given properties, points on a grid, and so on), 5 answers per puzzle and model, checked by its programs. "Beyond known" means right and not on the puzzle's list of known answers (4 puzzles).

| Arm | Right, Sonnet / Opus | Beyond known, Sonnet / Opus | Different answers in 5 runs (word and number puzzles) | Cost per call, Sonnet / Opus |
|---|---|---|---|---|
| Plain | 100% / 100% | 0 of 40 / 0 of 39 | 1.8 / 1.0 | $0.004 / $0.008 |
| Earlier project's critic, steps written, as a chain | 96% / 93% | 17 / 16 of 20 | **4.2 / 3.8** | $0.016 / $0.031 |
| **Candidates and a critic, as a chain** (answers already given listed) | **100% / 96%** | 15 / 18 of 20 | **4.8 / 4.2** | $0.007 / $0.015 |
| **Beat the drafts, as a chain** | **98% / 100%** | 15 / 13 of 20 | **4.8 / 4.8** | $0.007 / $0.013 |
| **Candidates and a critic, final answer only** | **100% / 98%** | **20 / 19 of 20** | 1.8 / 2.5 | $0.005 / $0.012 |
| Beat the drafts | 98% / 100% | 14 / 13 of 20 | 2.5 / 1.5 | $0.007 / $0.011 |
| Exclusion only | **82% / 85%** | 5 / 1 of 20 | 1.2 / 1.8 | $0.006 / $0.011 |
| Keep going with licensed long shot | 100% / 96% | 2 / 4 of 20 | 2.2 / 1.2 | $0.005 / $0.011 |

- **Candidates and a critic, one call, final answer only, is the best text for a different answer that is still right.** It went beyond known answers as often as the earlier chained version, at a third of the cost. But single runs repeat each other. To get several different answers, chain it with the answers already given: both chains matched the earlier chained critic on correctness, reach and variety at half its cost, final answer only.
- **Exclusion only is unsafe when one answer may be the only right one.** On the four puzzles with a single right answer, it gave 18 wrong answers of 40. Beat the drafts and both chains stayed right there (at most 1 wrong of 40), because their texts let the one right answer stand.
- **On this lab's bound tasks (run 2) the critic text gave 0 original answers of 24 on each model,** all but 2 of 144 claims right. It makes answers different, not better.

## Weaker effects (original answers, Opus / Sonnet)

- **Keep going alone:** 9 of 24 / 3 of 24.
- **Licensed long shot alone:** 6 of 12 / 2 of 12. It was the first single instruction to reach Sonnet.
- **Weakest case first** ("work out where the usual answer would fit worst, build from those cases"): 6 of 12 / 0 of 12. It doubles reply length.
- **Different-idea quota:** 3 of 12 / 0 of 12. Combined with keep going: 11 of 12 / 4 of 11, all right, but nothing new.
- **Disagreement mining** (show two earlier answers, build from where they differ): 4 of 6 / 2 of 6, with 5 wrong claims of 36.
- **Show and forbid** (show the model its own earlier answer, require a different idea): 3 of 6 / 2 of 6.

## What did not work

- **Asking it to think differently, in one call:**
  - "Think outside the box": 1 of 6 / 0 of 6.
  - Brainstorm twelve answers then select: 2 of 6 / 0 of 6.
  - Name a principle or an idea from another field first: 0 / 0.
  - Verbalised sampling (list answers with how likely others are to give them): 0 / 0.
  - Name your default answer and avoid it: 2 of 12 / 0 of 12.
  - Successor framing ("what replaced the usual answer"): 0 of 12 / 0 of 12.
  - The brief's own eight-candidates-and-critic method in one paragraph: 2 of 12 / 0 of 12.
- **Process habits copied from long replies:**
  - Collect six certain facts first: 0 of 24, below plain.
  - Unexpected observations first: 2 of 12 / 0 of 12.
  - Overshoot and retreat: 2 of 12 / 0 of 11.
  - Unused givens: 1 of 12 / 0 of 12.
- **Candidates and a critic on improvable answers** (the open-request winner, on integers and tic-tac-toe): 0 of 12 / 0 of 12, with or without the steps written out. It changes what is said, not how good it is.
- **Blind relay** (a second call improves an "angle" without the history): 1 of 12 / 1 of 12.
- **Length instructions** ("write at least N words of reasoning", "your reply should be long"): refused by the safety filter on both models.

## The pattern

Across every batch, one split holds:
- **What works:** mechanisms that give the model **material to work on** (good existing answers, its own earlier answers, a checker's report), or make it do **several rounds of work** (keep going).
- **What doesn't:** instructions that only ask it to think differently, however well documented in the literature.

Material buys reliability: the population loop is original about 9 times in 10. Rounds of work buy reach, mostly on Opus: keep going with long shot and the checker loop reach 14% of integers. Higher effort buys both, at the highest cost.

**A reading, not a result:** on the construction task, rounds of work bought nothing on Sonnet, while shown answers still worked. One explanation is that rounds of work pay where an answer can be improved in small steps (tightening a bound, adjusting a coefficient), and not where improving means building something new. There, showing better answers is what moves the model. This rests on one task and on Sonnet only, since Opus was refused.

## Which to use

| Situation | Use |
|---|---|
| You have a few good answers already (from earlier calls, other people, or a baseline) | **Population loop.** On Opus, when reach matters, add "as many objects as possible". |
| One call, no setup, Opus | **Keep going with licensed long shot**, full text, default or higher effort. On the third study's tasks the general wording was the weakest Opus arm (4 of 12, a third of its calls refused), so raise the effort first there |
| One call, no setup, Sonnet | Get a few plain answers first and use the population loop. Prompt text alone did little on Sonnet once rounding is removed; keep going at `--effort high` gave 4 of 6 (3 with rounding removed) on a small sample |
| Answers can be checked by a program, and reach matters more than cost | **Checker's report, then keep going** |
| Correctness matters more than originality, on Sonnet | Population loop with keep going (no wrong tic-tac-toe claims), or keep going with different-idea quota (all right, less new) |
| Improving means a new construction rather than a small step (sets, designs, layouts) | **Population loop.** Prompt text alone did nothing on Sonnet there; on Opus, expect safety-filter refusals on long improvement work |
| An open request whose answer is a list of short items (names, titles, ideas) | **Candidates and a critic** in one call, or **beat the drafts** with three plain drafts (both about equal). The general keep going text alone moves the answer only a little. Many runs that must differ: list the answers already given |
| A short answer that must be right and should be unexpected (a word, a number, an example) | **Candidates and a critic**, final answer only. Not exclusion only: it breaks answers where one answer is the only right one. Several different answers: run it as a chain, listing the answers already given |
| An answer that should be better, not just different (a bound, a design, a construction) | Not candidates and a critic (0 of 24): use the population loop or keep going with licensed long shot |
| Cost is no object | Plain prompt at maximum effort; the mechanisms above are cheaper ways to get most of it |

**Note of 17 December 2026, from the third study and its follow-ups.** Two rows above are out of date. On Sonnet, a plain request at effort `high` matched or beat the levels for the same tokens (23 of 28 original replies, against 19 of 28 for beat the drafts and 20 of 28 for level 4), so raise the effort before getting plain answers for the population loop. "Plain prompt at maximum effort" is not safe as a general rule: on Opus both `xhigh` calls tried on construction tasks were refused, after 143,000 and 166,000 output tokens, and the one Sonnet `xhigh` call on a construction task (the `divchain` pricing call, about 183,000 tokens) was refused too. On Opus, none of the 36 plain and effort `high` calls of the third study was refused. Budget for refusals and cap each call's cost.

## Limits

- **Open requests were tested only as short lists** (batches 18 and 19), by overlap with plain replies, not by quality; and on 11 short-answer puzzles (decision 13), by a program's check. Open-ended writing, longer answers and design remain untested.
- **Three tasks:** two worlds whose answers are short formulas (number theory bounds and tic-tac-toe, plus conditions on the same two worlds), and one construction task whose answers are sets (sets without arithmetic progressions; batch 16). All are checkable by a program. In the construction task, N = 50 had no room (the textbook set is already the largest possible), so only N = 100 and N = 200 could show originality. Open-ended writing or design was not tested, so the findings are a strong hint for such tasks, not evidence.
- **Small samples:** usually 6 answers per mechanism per model and task, sometimes 12 to 24. More than 30 arms were tested, so a single p-value near 0.03 is weak evidence. The population loop passes a corrected threshold (about p < 0.002) on both models; keep going with long shot and the checker loop pass it on Opus only.
- **One wording per mechanism,** except keep going with long shot (three wordings).
- **"Original" means beating a plain pool somewhere.** Rounding tweaks and local tuning count, which flatters incremental mechanisms (the checker loop, Sonnet's population answers). Reach figures are given to offset this.
- **Costs are API-price equivalents** reported by `claude -p` on a subscription.
- **Safety-filter refusals on Opus.** On the construction task, Opus was refused in 7 of 11 calls that asked it to improve (none of 13 plain calls), often after 10 minutes or more, at up to $2.34 a call. This is treated as a limit: no wordings were tried to get past the filter, and none should be. Budget for it, and cap each call's cost, before using these mechanisms on Opus for long improvement work.

## Open questions (optional later batches)

- The 5 held-back Opus tic-tac-toe calls of the population loop with long shot (about $4).
- ~~The population loop at `--effort high` on Sonnet: material plus thinking on the weaker model.~~ Run on 17 December 2026 as follow-up A (the beat-the-drafts text, 28 calls, the third study's tasks): 23 of 28 original replies against 23 of 28 for a plain request at effort `high`. Not shown to add; 5 of 28 calls refused.
- The population loop with the checker's report on the shown answers: material plus feedback.
- Whether beat the drafts keeps its effect on longer open answers (paragraphs, plans), where matching items by words no longer works, and whether its new items are as good as plain ones (this needs judges, human or model).
- Whether the general keep going text regains its effect if it asks for the rounds to be written out (which a page-based check declined).
- Whether the population loop reaches further on constructions with a second round or "as many objects as possible" (Opus gained 1 number of the 2 left at N = 100, and 1 of the 4 at N = 200).

## Added on 9 December 2026: batches 21 and 22

This file was written before two control batches. Their results are in `research.md`, Part 3, "Controls added after the second review", and in `decision-log.md`. In short:

- **A one-line instruction** ("Give unusual answers that most people would not think of.") matched candidates and a critic for a different answer: overlap with plain replies 10% / 18% against 18% / 14% on open requests, and 35 of 40 against 39 of 40 beyond the known answers on the puzzles (p = 0.20). On the bound tasks it gave 1 original answer in 24. The skill keeps the critic as a judgement and recommends trying the one line first.
- **The skill's general texts on the bound tasks:** level 2 as worded gave Opus 7 of 12 and Sonnet 2 of 12 (1 with rounding removed); level 4 as worded gave Opus 10 of 11 and Sonnet 8 of 12.
- **Beat the drafts with a separate set of drafts for each reply** moved open-request replies as far as with shared drafts (11% / 14%), with less repetition.
- **Quality on open requests** is left to the person asking. A model panel was run and set aside; none of its figures are used. Statements in this file about chains drifting away from the request rest on reading examples and are withdrawn.

## Added on 15 December 2026: the third study on Sonnet

A third study ran the mechanisms on seven tasks of new kinds (boards, shortest derivations, worst inputs, points in a square, longest paths), with the task as the unit and one test fixed in advance. Details are in `study3-plan.md` and in `decision-log.md`, "Third study, part (b)". On Sonnet, 140 calls:

- **Beat the drafts held up on new tasks.** Original replies in 19 of 28 calls against 7 of 56 for a plain request (p = 0.031 over the 7 tasks). On one task, worst inputs for sorting, it gave 0 of 4: short replies, three of which repeated a draft's values.
- **Level 4** (beat the drafts, then keep going): 20 of 28.
- **A plain request at effort `high` did as well or better for the same tokens on average:** 23 of 28, counting the three drafts in the mechanisms' cost. No mechanism was run at effort `high` in the batch (see the follow-ups at the end of this file). On Sonnet, raising the effort is the simpler route on scored tasks like these.
- **Against keeping the best of a few plain replies** (up to 7, where one half means "as good as sampling"): effort `high` 0.75, beat the drafts 0.68, level 4 0.67. Beat the drafts was below one half on the worst-inputs task, and its lead is not significant over 7 tasks (p = 0.078). (Corrected after review round 5: an earlier line here compared these figures with a plain reply's own, which overstated them.)
- **No wrong answers** in the 84 replies of the three.

## Added on 16 December 2026: the third study on Opus

The Opus part was run on three of those tasks (points in a square twice, longest paths once), 72 calls. A fourth task was dropped on cost before any answer was scored. Nothing here is a test: three tasks are too few. Details are in `decision-log.md`, "Third study, part (c)".

- **Beat the drafts:** original replies in 9 of 12 calls, 3 of 4 on each task, against 2 of 24 for a plain request. **Level 4:** 8 of 12.
- **A plain request at effort `high`:** 5 of 12. Beat the drafts was ahead of it on all three tasks, but used about 2.2 times the output tokens once its three drafts are counted ($3.11 against $1.38 a reply). So on Opus this does not show the mechanism beats thinking longer at the same price; it shows more original replies for more than twice the price. Read from the records after the fact, the better of two plain replies at effort `high` did about as well for about the same tokens (13 of 18 pairs against 9 of 12 and 8 of 12), so at equal tokens this is not shown. A plain request at effort `xhigh` on Opus, to match their tokens, was tried in a follow-up run after scoring and was refused (see the end of this file).
- **Keep going alone (level 2):** 4 of 12, and behind taking the best of a few plain replies on all three tasks (0.32, where one half is level). Beat the drafts was ahead of that (0.68); level 4 was level with it (0.53).
- **Refusals:** 8 of the 36 calls of the three mechanisms were stopped by Claude's safety check (label "reasoning_extraction") after 4 to 34 minutes, and none of the 36 plain and effort `high` calls. The stops go with long replies, so part of this may be length. Keep going lost 4 of 12, level 4 3 of 12, beat the drafts 1 of 12. A refused call still costs.
- **No wrong answers** among the replies given.

**Both models together.** Beat the drafts gave more original replies than a plain request on new kinds of task on both models. Against thinking longer it is no better on Sonnet at equal tokens, and untested at equal tokens on Opus (the one plain Opus arm tried near their tokens was refused; see below). Read from the records after the fact, the better of two plain replies at effort `high` did about as well for about the same tokens (13 of 18 pairs against 9 of 12 and 8 of 12), so at equal tokens this is not shown.

## Added on 17 December 2026: follow-up runs after the third study was scored

Two small runs, planned before their calls (`study3-plan.md`, "Follow-up runs after review round 5") and made after scoring. Code `lab/study3follow.py`, score `results/study3-follow-score.txt`.

- **Beat the drafts at effort `high` (Sonnet, 28 calls, the same 7 tasks and drafts):** original replies 23 of 28, against 23 of 28 for a plain request at effort `high`. One test fixed in advance (T3): mean difference 0.00, p = 1.00, interval -0.38 to 0.25. Not shown to add to effort `high`. T3 is a planned follow-up, not part of the confirmatory family.
- **Described beside it:** gap closed 0.61 against 0.50 (p = 0.44). 5 of 28 calls were refused by the safety check after 280,000 to 476,000 output tokens (`heilbronn` 3, `queens` 1, `snake` 1); plain at effort `high` had no refusal. Tokens with drafts counted 161,000 a call against 60,000 (2.7 times); cost $1.64 a call against $0.60. Against beat the drafts at default effort: original +0.14 (p = 0.63), gap closed +0.26 (p = 0.25).
- **A plain request at effort `xhigh` on Opus (12 calls planned):** stopped after its 2 price-check calls. Both were refused by the safety check, after 143,000 and 166,000 output tokens ($6.28). Nothing scored. The Opus comparison against thinking longer stays open, and Opus is refused on long replies even with no mechanism in the prompt.
- **Cost:** 32 calls made, $46.10 recorded. The skill's shipped text was unchanged at that point.


## Added on 17 December 2026: the skill's new text, run as installed

The skill's text was changed in seven places and run as installed in 54 calls (`skillfrozen-plan.md`, "The retest as run"). Four of five bars were met. What it supports for someone applying the mechanisms through the skill:

- **Name the level for a better answer.** Level 3 named: Sonnet started three or more draft writers in 8 of 8 calls, Opus in all 8. Original replies at level 3: Opus 6 of 8. At level 4, Opus 7 of 8.
- **With no level named, Opus fetches drafts and Sonnet does not.** A draft writer was started in 5 of 6 Opus calls and 0 of 5 Sonnet calls. So on Sonnet, name the level. Opus was original in 5 of 6 calls with no level named, at a median $1.49 a call.
- **Fetching drafts did not by itself make Sonnet's replies original.** Level 3 on Sonnet: 4 of 8, all on one task.
- **Not tested (four of the seven changes):** the effort advice, the rule that a level and raised effort are one or the other, a declined level 4 call, and the note that picking the best of several plain answers is no longer listed as useless. Bars were set by the person who made the changes, with 3 or 4 calls a cell, and no significance test was run.


## Added on 21 December 2026: the third study repeated on an OpenAI model

The third study was run again on OpenAI's gpt-6.2-astra through the Codex command line (`gpt-plan.md`; `research.md`, Part 5). Seven tasks, 168 scored calls, none failed or refused. Code `lab/gpt_study3.py`, a second scoring `lab/gpt_rescore.py`, its output `results/gpt-6.2-astra-rescore.txt`.

- **Beat the drafts against a plain request:** 26 of 28 original replies against 5 of 56. The one planned test was confirmed (mean difference over tasks 0.84, p = 0.016).
- **Against thinking longer:** a plain request at effort `high` gave 28 of 28 at about 1.3 times the tokens (11,900 against 9,200 a reply, drafts counted). The two are not shown to differ (-0.07, p = 0.50). This arm was chosen after the batch was scored. One effort level up from the default (`medium`) gave 10 of 28 at 3,500 tokens.
- **For someone applying the mechanisms,** the reading is the same as on Claude: raise the effort first, and show drafts to beat when that is not possible.
- **Not run there:** keep going, level 4, the one line and the installed skill. On gpt-6.3-astra nothing was run beyond a plain pilot, where plain replies already reached the best known value on 9 of 12 tasks.
