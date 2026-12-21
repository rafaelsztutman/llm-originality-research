# Decision log

One entry per use of the method: candidates, what was discarded and why, the choice, and how it was checked.

Chosen so far (excluded from later choices): see the list at the end of this file.

**Names.** On 9 December 2026 the skill, its page and the project were renamed from "creativity engine" to "creativity booster" (see "The skill, page and project renamed"). Entries written before that keep the old names (`creativity-engine`, `engine/`), since they record what was run under them; "Where things stand" uses the new names.

---

# Where things stand (updated 17 December 2026: the third study and its two follow-up runs are done and scored; the skill's new text is frozen (the fourth), installed and retested as installed: 54 calls, $37.38, four of five bars met; review round 6, on the package as it then stood, gave Research 6.5 and Skill 5.5 (round 5: 6.4 and 5.0); the analyses that need no model call are done; a fifth skill text is drafted, not frozen, with a 72-call retest proposed at $25 to $40; that retest waits for the user's answer, and no experiment call is agreed)

**Read first.** The bullets below are in the order they were written, from 4 December on. For the present state read the last ones: "Third study in all", "Review round 5", "Follow-up runs", "The fourth freeze and its retest", "Review round 6", "Analyses after round 6", "A fifth text, drafted" and the last "Next".

- **Goal, as the user restated it:** mechanisms that can be applied to a prompt and significantly improve the creativity and originality of a strong model's output. Effort-level findings are a yardstick and a clue, not the product.
- **Done:** batches 1 to 19, decision 13's runs 1 and 2 (batch20a, batch20b), batches 21 (parts A, B and C) and 22, the skill-in-use pilot, the confirming batch (all four parts), the skill-in-use batch (all parts), pilots 11, 13, 15, 16, 18, 19, 20a, 20b and 21, an effort pilot, pilot 6 and pilot 7. Batch 7b was the transfer test on conditions; batch 8 the wording check. Results are in the sections below.
- **Best mechanisms so far (original calls, Opus / Sonnet):** population loop (shown the 3 best plain claims, asked to beat them; an arrangement that needs earlier answers) 18 of 18 / 15 of 18, and held out (shown batch 1's best, scored against unseen batch 10) 12 of 12 / 10 of 12 (cheap, $0.27 / $0.05 an answer; widest originals moderate, Opus 1,570 integers; Sonnet tic-tac-toe 7 of 27 claims wrong); keep going with licensed long shot 20 of 24 / 9 of 24, Sonnet 4 of 24 with bounds rounded down (review round 2) (prompt text only; Opus widest 14.4% of integers, near high effort, at about $0.22 an answer; 2 wrong claims of 144); keep going after the checker's report 12 of 12 / 7 of 12, Sonnet 4 of 12 rounded down (needs a checker, $0.44 an answer); keep going with different-idea quota 11 of 12 / 4 of 11 (all right, but nothing new); keep going alone 9 of 24 / 3 of 24 (against the larger pool). Plain: 1 of 48 / 0 of 48 (24 plain answers per cell since batch 10; every leading result held against the larger pool). Plain at effort high: 3 of 12 / 3 of 24.
- **Length:** the leading prompts work mostly by making the model spend more thinking on improving its answer. On Opus the text does nothing at low effort (batch 7a, 0 of 12). On Sonnet the text seemed to add beyond length in integers (low effort with the text 8 of 12, plain at high effort 0 of 12), but with bounds rounded down it is 2 of 12, and the claim is withdrawn (review round 2). Worded length controls are refused by the safety filter.
- **Yardstick:** the plain prompt at `--effort xhigh` gave original claims in 18 of 20 calls, far wider than any instruction. It costs $1.84 to $2.50 per Opus call, so it is not run again without asking.
- **Transfer:** the population loop carries over to conditions best (Opus 11 of 13, Sonnet 11 of 14, 6 wrong of 81; batch 14). Keep going with long shot carries over to conditions on Opus (6 of 12 original against plain's 0 of 24, all right). On Sonnet it carries over partly (4 of 12), and in tic-tac-toe 6 of its 18 conditions were wrong.
- **Wording:** a paraphrase of keep going with long shot keeps most of the effect; a two-sentence short form loses it and adds wrong claims. Use the original wording in full (`MECHANISMS["keep_long_shot"]` in `lab/prompts.py`).
- **Review and screen (7 December):** the critic no longer discards the familiar. The batch 11 screen found the population loop (shown the best plain claims, asked to beat them) original in 12 of 12 answers, including all of Sonnet's. Show and forbid and disagreement mining work more weakly. The famous one-call diversity prompts gave nothing. Batch 12 confirmed the population loop (Opus 18 of 18, Sonnet 15 of 18 over both batches); adding keep going with long shot to it costs 3.3 times as much on Opus and reaches no further. Batch 13: a second population round is not a reliable gain (8 of 22 original against plain plus round 1, against 10 of 58 for more round 1 samples, p = 0.07); it pushed far in Opus integers (2,253 more integers, 4 of 18 claims wrong) and found nothing in Opus tic-tac-toe. Batch 14: the loop's originality holds against plain answers it never saw (22 of 24, against 4 of 48 for plain), and it transfers to conditions (Opus 11 of 13, Sonnet 11 of 14 with pilot 13), more often than keep going with long shot. Its weak point is width. Batch 15: asking for "as many objects as possible" widened Opus's integer answers twelvefold (median) but nothing else; adding the long shot gave no width and more wrong claims on Sonnet.
- **Deliverable:** `mechanisms.md` (written 7 December 2026 at the user's request) is the catalogue of prompt mechanisms: exact texts, results, costs, what did not work, and which to use when. Keep it in step with this log after any new batch.
- **Batch 17 and pilot 16 (7 December):** lowering the long-shot level to 50% or 30% gets the allowance spent (12 wrong of 141 scored claims; first given as 15 of 144, corrected 9 December) but cuts Opus originality (13 of 24 against 20 of 24): keep 70%. Pilot 16: sets without progressions is a good new task (plain gives the base-3 default); routing is too costly on Opus; keep going with long shot was refused twice on Opus on the new tasks.
- **Batch 16 (8 December), sets without progressions:** the population loop transfers to constructions (Opus 4 of 4, Sonnet 5 of 6, against 1 of 13 and 0 of 13 for plain; all right; scored on N = 100 and 200, since N = 50 has no room above base-3). On Opus it closed half the gap to the largest possible set at N = 100 and a quarter at N = 200, without copying the shown sets. Keep going with long shot and the checker's report did nothing on Sonnet (base-3 every time); on Opus they are untested, because the safety filter refused 7 of 11 non-plain calls, at up to $2.34 each. Refusals are treated as a limit, with no wording tried to get past them. `mechanisms.md` was updated on 8 December with the first session's fixes: the N = 50 ceiling, the gap to the optimum, Opus untested, the pattern labelled as a reading with its construction caveat, a new row in "Which to use", and limits.
- **Pilot 18 (8 December, $0.17):** plain replies share items in all three open requests (names, uses for a brick, running gifts). On names, beat the drafts left the plain set entirely on both models (one call each). The general keep going text did not: its replies were as short as plain ones.
- **Batch 18 (8 December, $1.79), open requests (names, uses, gifts, titles, party themes):** the skill's beat-the-drafts text cut the share of items also found in unseen plain replies from 69% to 6% (Sonnet) and from 78% to 14% (Opus); p < 0.0001. Its replies were also less alike each other. The general keep going text cut it only to 51% and 63%. Quality and fit are unmeasured.
- **Pilot 19 (8 December, $0.17):** on names, the earlier project's critic text with the steps written out (D) left the plain set entirely and was not refused, while the same text with the final answer only (A) behaved like plain on Sonnet. Exclusion alone (E) matched beat the drafts.
- **Batch 19 (8 December, $4.20):** on the five open requests, the earlier project's candidates-and-critic text, with the final answer only, cut overlap with unseen plain replies to 18% (Sonnet) and 14% (Opus). That beats keep going in 10 of 10 cells and is level with beat the drafts, with no draft calls. Exclusion alone matched beat the drafts on overlap, but its replies repeat each other more. Written-out steps mainly add variety. Showing the answers already given removes repetition. Pilot 19's hint about final answer only was wrong.
- **Pilots 20a and 20b (8 December, $0.34):** on the earlier puzzles, all 16 answers were valid; the critic found beyond-known p10 words on both models, beat and exclusion did on Sonnet, and keep going with long shot gave defaults. The earlier critic text on tic-tac-toe was all right and not original (one call each). p18's non-default check depends on point order.
- **Runs 1 and 2 of decision 13 (8 December, $5.31 with pilots, 488 calls):** on the earlier project's puzzles, candidates and a critic in one call (final answer only) went beyond known answers 20 of 20 (Sonnet) and 19 of 20 (Opus), all but one right, as well as the earlier chained critic at a third of the cost, but its answers repeat each other. Beat the drafts 14 and 13 of 20. Exclusion only gave 18 wrong answers of 40 on the puzzles with one right answer. Keep going with long shot did little. On integers and tic-tac-toe, the critic text (both forms) gave 0 of 24 original on each model: it makes answers different, not better.
- **Chains on the puzzles (8 December, $2.35, 220 calls):** the critic chain and the beat-the-drafts chain both matched the earlier chained critic (right 96 to 100%, beyond known 13 to 18 of 20, 4.2 to 4.8 distinct answers per five) at half its cost, and stayed right on the one-answer puzzles (critic chain 0 wrong of 40, beat chain 1).
- **Skill (8 December):** the live skill is now the combined skill (candidates and a critic at level 1 for open requests, moved to level 2 on 9 December, the two-aims table, answers already given, "beat, never only differ"), on the user's instruction in the first session. The old one is in `skill/creativity-booster-workspace/skill-before-combined/` (in the repository, not in the package). README and evidence summary updated; package rebuilt.
- **Installed and tested (8 December):** the skill is installed in `~/.claude/skills/creativity-booster`; `booster/index.html` follows the combined skill (aim switch, chains) and is republished, checked with a stand-in only. The skill tests, iteration 2, one run per cell (`skill/creativity-booster-workspace/iteration-2/`, in the repository; the package carries the summary and each run as `skill/test-results/`), passed: combined skill 6 of 6, 6 of 7 and 8 of 8; previous skill 6 of 6, 7 of 7 and 5 of 8.
- **Review round 2 (8 December, evening):** research 6.0 (was 5.4), skill 5.7 (was 5.8). Rounding every bound down lowers Sonnet's keep going with long shot to 4 of 24, the checker loop to 4 of 12 and held-out population to 21 of 24 (Opus unchanged); two claims withdrawn. New: `research.md`, `all-mechanisms.md`, `lab/robust.py`, `lab/opencells.py`; skill at 193 lines; package ready to push but not pushed. Open with the user: licence, and the user's first name in the packaged log.
- **Batch 21 (8 and 9 December, about $23.01):** on open requests, a bare instruction to give unusual answers cut overlap with unseen plain replies as far as candidates and a critic did (10% / 18% against 18% / 14%, Sonnet / Opus; sign test p = 1.0 between them). Separate drafts per reply kept the overlap of beat the drafts and halved repetition between replies. On the bound tasks (part B), the skill's own texts work: level 1 (keep going, final answer only) Opus 7 of 12, Sonnet 2 of 12 (1 with rounding removed, that is with bounds rounded down); level 4 (drafts, then keep going) Opus 10 of 11, Sonnet 8 of 12; 2 wrong claims of 138. Level 1 is weaker on Opus than the tested keep going wording (58% against 83%), and on Sonnet only the levels with drafts hold. The blind model panel (part C) was run but is **not used as evidence**: The user does not trust a model panel, and quality on open requests depends on the asker's taste. No opinion-based judging, by a model or by people, is to be proposed for open-request quality. Open requests carry only the measured distance from plain replies; "better" rests only on tasks a program checks.
- **Batch 22 (9 December, $1.72, 134 calls):** the one-line instruction "Give unusual answers that most people would not think of." on both studies' tests. On the first study's 11 puzzles it came close to candidates and a critic on every checked measure: right 96% / 100%, not the default 60% / 64% against 64% / 62% (Sonnet / Opus), and beyond known answers 35 of 40 against the critic's 39 of 40 (Fisher p = 0.20; corrected on 9 December from shares of all answers). It used about two thirds of the output. On the bound tasks it did nothing (Opus 1 of 12, Sonnet 0 of 12, as "think outside the box"). So it holds where the test is leaving the default and staying right, and fails where the test is beating a score. The mechanisms with a measured advantage over an instruction are those for scored tasks (keep going on Opus, beat the drafts, the checker loop) and, for repeated calls, separate drafts and chains.
- **the user's decisions (9 December):** keep candidates and a critic in the skill (the critic scores slightly higher, and the user judges one line may be more fragile; that hypothesis is untested), and recommend the one line as the first thing to try, alongside the skill, so people can compare both. The first session applied this to `research.md`, `SKILL.md`, `README.md`, `all-mechanisms.md`, `sources.md` and the booster page's lab note, and rebuilt the package. `mechanisms.md` and `reviews.md` are not yet updated for batches 21 and 22, and no new review round has been run.
- **Review round 3 (9 December):** research 6.0 (unchanged), skill 5.0 (was 5.7); all five reviewers gave 6 and 5, and the headline figures they recomputed held. The skill fell because its level 1 for open requests is not shown to beat the one-line instruction; four of five say to make the one line level 1 unless the critic beats it, against the user's decision to keep the critic. Other agreed gaps: no compute-matched control, the skill in use tested by three single runs with no baseline without the skill and no trigger tests, fit to a request's stated limits unchecked though a program can check it, level 2 naming high rather than maximum effort, selected drafts on the bound tasks, sign tests over 10 cells treated as independent (5 of 5 requests gives p = 0.0625), and no confirming batch. The first session fixed stale lines in `README.md`, `sources.md`, `SKILL.md`, `research.md` and `mechanisms.md`. Batch 17's wrong claims are corrected to 12 of 141 (p = 0.006).
- **Levels revised (9 December), on the user's decision after round 3:** level 1 is now the one line "Give unusual answers that most people would not think of." for open requests only, with a check against the request. Level 2 is the method with no drafts: candidates and a critic on open requests, keep going with one licensed long shot on scored tasks. "Think harder" is no longer a level; a section "More thinking, at any level" says to raise effort as far as affordable. Levels 3 and 4 are unchanged. Applied to the skill, `texts.md`, the booster page (republished), `research.md`, `all-mechanisms.md`, `sources.md` and `README.md`.
- **Analyses with no model calls (9 December):** on open requests, plain replies keep the request's stated limits 180 of 180; the mechanisms break Sonnet's word limit in about one reply in ten, and Opus's in at most one reply per arm (`lab/openfit.py`). On compute, beat the drafts reaches what the highest effort reaches at a tenth (Opus) to a fifth (Sonnet) of the output tokens, not counting its draft calls; for keep going on Opus it stays open, with no plain run between 3,400 and 98,000 tokens. The compute-matched control is now "Partly" answered.
- **Skill-in-use pilot (9 December, 4 calls, $1.51):** `claude -p` with Claude Code's default system prompt, the installed skill, and only the Skill, Read and subagent tools (no shell). The skill was invoked in 4 of 4 calls when named, with no permission denied, and the no-shell limit held. All bound-task claims were true, and Opus level 3 was original with rounding removed. Each call carries about 40,000 tokens of fixed overhead ($0.06 Sonnet, $0.12 Opus). One run per cell: a check of cost and setup, not a result.
- **Confirming batch prepared, not agreed:** two new worlds (`permutations`, `graphs`; tests pass) and a plan written before any call (`confirm-plan.md`, `lab/confirm.py`). It has 416 calls (plain, one line, plain at high effort, keep going, beat the drafts with drafts not picked) and four Holm-corrected Fisher tests, at about $32.
- **Confirming batch, part 1 of 4 (9 December, $3.36, 104 calls, all usable):** Sonnet on permutations. Original replies with rounding removed: plain 0 of 24, one line 0 of 20, plain at high effort 0 of 20, keep going 2 of 20, beat the drafts 0 of 20 (3 wrong claims of 60). With drafts not picked, Sonnet's beat-the-drafts replies mostly take the minimum of the drafts' bounds, which is never strictly tighter than the best plain bound. Interim only: test C3 waits for graphs on Sonnet.
- **Confirming batch, part 2 of 4 (9 December, $10.44, 104 calls, all usable):** Opus on permutations. Original replies with rounding removed: plain 0 of 24, one line 0 of 20, plain at high effort 0 of 20, keep going 0 of 20, beat the drafts 4 of 20. The four originals each add a new square-root term using lds or des alongside inv. Interim tests: C2 (beat the drafts, Opus) 4 of 20 against 0 of 24, p = 0.036 uncorrected, 0.14 Holm-corrected; C1, C3 and C4 all 0 against 0. On this world keep going gave Opus nothing (20 of 24 on the old tasks in batches 5 and 6). If graphs agrees, C1 and C4 fail, and level 2's claim for scored tasks must be narrowed. (Graphs did not agree: C1 and C4 were confirmed in part 4.) Batch so far $13.80 of the $45 cap.
- **Confirming batch, part 3 of 4 (9 December, $3.21, 104 calls, all usable):** Sonnet on graphs. Original replies: plain 0 of 24, one line 2 of 20, plain at high effort 4 of 20, keep going 4 of 20, beat the drafts 17 of 20. Every original uses one of two bounds missing from the plain pool, mostly an edge-count square-root bound. Beat the drafts reached it far more often but found nothing the other arms never reached. **Sonnet's half is complete. Test C3 (beat the drafts against plain, Sonnet) passes:** 17 of 40 against 0 of 48, p = 1.4e-07, Holm-corrected 5.8e-07. But all 17 come from graphs and none from permutations, so the effect is in one of the two new worlds only. Both Sonnet predictions held: one line 2 of 40, keep going 6 of 40. Batch so far $17.01 of the $45 cap.
- **Confirming batch, part 4 and final result (9 December; part 4 $10.98; whole batch 416 of 416 usable, 0 refusals, $27.99 of the $45 cap):** graphs on Opus gave plain 1 of 24, one line 0 of 20, plain at high effort 1 of 20, keep going 13 of 20, beat the drafts 18 of 20. **All four planned tests are confirmed pooled (Holm-corrected):**
  - C1, keep going against plain on Opus: 13/40 against 1/48, p = 0.00034;
  - C2, beat the drafts against plain on Opus: 22/40 against 1/48, p = 2.5e-08;
  - C3, beat the drafts against plain on Sonnet: 17/40 against 0/48, p = 4.3e-07;
  - C4, keep going against plain at high effort on Opus: 13/40 against 1/40, p = 0.00067.

  No claim goes the other way in a world, but C1, C3 and C4 come wholly from graphs (no difference on permutations). Only beat the drafts on Opus replicates in both new worlds. Both untested predictions held (one line at most 2 of 40; keep going on Sonnet 6 of 40). Limits: two worlds of the same kind, 20 replies per cell, keep going on Opus original only where replies ran long.
- **Skill-in-use batch prepared (9 December, no model calls):** the user approved 20 trigger prompts (`lab/triggers.py`, 10 that should start the skill and 10 near misses). `skilluse-plan.md` was written before any call: 118 calls in three parts (bound 24, open 54, trigger 40), all measured by program, with the support bars stated in advance. A six-call cost check comes first. `research.md` now has a section on the confirming batch.
- **Skill-in-use cost check (9 December, 6 calls, $1.53):** all usable, no refusals. Trigger so far 2 of 2 right on each model. Calls without the skill are cheaper than assumed ($0.04 Sonnet, $0.09 Opus). **It found a defect in the skill:** at level 3 the draft subagents get the user's request unchanged. On an open request that matches the skill's description, Opus's drafters called the skill themselves and started their own drafts (6 Skill calls and 12 subagent starts by subagents, $1.04 for five names). So the drafts were not plain. Sonnet did not do this.
- **Skill fixed (9 December, no model calls), on the user's "Yes, fix it now":** level 3, step 2 now gives each draft writer the request unchanged plus one line: "Answer this directly, without using any skill or starting any subagent. Reply with your final answer only." With `claude -p`, skills are also switched off. The skill's description is unchanged. Applied to all three SKILL.md copies (identical) and the package's `.skill` file. `skilluse-plan.md` records the change in a dated last section and adds a count of skill calls by subagents, which should now be zero. The new wording is not yet run.
- **Skill-in-use, bound part (9 December, 22 calls, $7.59; batch so far $9.13 of $30):** all usable, and no skill call by any subagent, so the fix stopped the recursion. Original replies with rounding removed: Sonnet no skill 0 of 6, skill at level 3 2 of 6; Opus no skill 1 of 6, skill at level 3 6 of 6. All 72 claims right. The planned test passes: 8 of 12 against 1 of 12, p = 0.0094. **But Sonnet did not do level 3:** in all six calls it called the skill, started no draft writers, and said so. Before the fix it started three every time. The likely cause, not proven, is that Sonnet read the fix's imperative line for draft writers as addressed to itself. So Sonnet's 2 of 6 is the installed skill's behaviour, not a test of beat the drafts. Opus started three drafts every time.
- **Renamed (9 December, no model calls), at the user's request ("Rename all of it"):** the skill is now `creativity-booster` (installed at `~/.claude/skills/creativity-booster`, folders `skill/creativity-booster…`, packaged as `package/dist/creativity-booster.skill`). The page is `booster/`, titled "Creativity Booster" and republished. The project is "creativity booster". The description and instructions are unchanged. Earlier log entries and `reviews.md` keep the old names. The four old-name trigger calls are kept apart and will be rerun under the new name.
- **Level 3 reworded and Sonnet rerun (9 December, 6 calls, $1.07; batch so far $10.20 of $30), on the user's "Yes, reword and rerun":** step 2 now tells the reader to start the three draft writers itself, and says the limits are for the draft writers. The added line is described, not quoted as an imperative. Sonnet then started three draft writers in 4 of 6 calls (was 0 of 6), and no subagent called the skill. Original with rounding removed: 1 of 6, and that one had no drafts. The four drafted calls gave 0 of 4 (4 of 4 without removing rounding), because the drafts all gave the best plain bound and Sonnet only rounded it down. Sonnet with the skill at level 3 is 3 of 12 over both runs, against 0 of 6 with no skill. On integers inside Claude Code, Sonnet's beat the drafts with drafts nobody picked has not reproduced the old 15 of 18 (in the confirming batch, unpicked drafts gave Sonnet 17 of 20 on graphs and 0 of 20 on permutations).
- **Skill-in-use, open part (9 December, 54 calls, $3.09; batch so far $13.29 of $30):** names, uses and gifts inside Claude Code, under the new name. Mean overlap with the same model's earlier plain replies: no skill 56%, one line 25%, the skill at level 2 10%. **The planned test passes:** the skill overlaps less than no skill in 6 of 6 cells, p = 0.03. The one line beats no skill in 5 of 6 cells. The skill beats the one line in 3, loses in 1 and ties in 2. Stated limits kept: 18, 17 and 16 of 18 (all misses an item over the word limit). The skill costs about six to seven times the one line ($0.084 against $0.014 on Sonnet, $0.181 against $0.027 on Opus). This measures difference, not quality.
- **Skill-in-use, trigger part and final result (9 December; trigger 40 calls, $5.05; whole batch 128 calls, $18.34 of $30, all usable, no refusals):** with nothing naming the skill, it started on 10 of 10 prompts that should start it and 0 of 10 near misses, on each model. Only the prompt naming level 3 started drafts, and no subagent called the skill in any call. **All three bars set before the first call were met:** bound 8 of 12 against 1 of 12 (p = 0.0094), open 6 of 6 cells, trigger 10/10 and 0/10 on each model. Qualifications:
  - the bound result is Opus's (6 of 6 against 1 of 6);
  - Sonnet at level 3 was 3 of 12, beating its drafts only by rounding;
  - two faults in level 3 were found and fixed during the batch, with the plan amended openly;
  - on open requests the one line did most of the work at about a sixth of the skill's cost.

  Written into `research.md`.
- **Skill, page and review round 4 (9 December, no experiment calls), on the user's "Yes, do both":** the skill's evidence lines now say Sonnet's level 3 depends on the drafts (15 of 18 picked; 17 of 20 and 0 of 20 unpicked on the new tasks; 3 of 12 inside the skill), and give the confirming and skill-in-use batches. The skill's steps are unchanged. The booster page notes both batches and gives 39 of 80 with unpicked drafts. **Round 4: research 6.4 (was 6.0), skill 5.4 (was 5.0)**, with every recomputed figure holding. Agreed weaknesses:
  - two tasks, with the task as the unit;
  - compute not separated from the instruction;
  - a shipped text that matches no tested version;
  - levels 1 and 4, the checker loop, "answers already given" and the unnamed level never run as installed, and no shell;
  - a low yes-or-no bar for "original";
  - cells that are not independent;
  - author-written trigger prompts run once.

  Stated errors were corrected in `research.md`, `README.md`, SKILL.md, `mechanisms.md`, the two plans and `lab/skilluse.py` (session identifiers removed from the records), and in this log.
- **Frozen-skill batch prepared (9 December, no experiment calls):** the user left the choice open ("Sure."), and the first session chose the frozen-skill rerun over more tasks, since the skill is the deliverable and rated lower. Before freezing, the skill gained a fixed closing line stating the level used, because 18 of 20 triggered replies had not said which level they used. That line is untested. The text is now frozen: SKILL.md `afac319b…`, `references/texts.md` `bdc28ec6…`, the same in all three copies. The runner refuses `fz` calls if the installed copy differs. The plan (`skillfrozen-plan.md`, written before any call) has 230 calls:
  - **scored, 80:** two bound tasks; no skill, no skill at maximum effort, and levels 2, 3 and 4; six Holm-corrected Fisher tests, with per-task counts and a graded `width` measure;
  - **level not named, 30:** bars for calling the skill, the closing line and the default level;
  - **trigger, 120:** 30 new prompts by a subagent that was not fully blind, at least 16 of 20 and at most 2 of 20 per model.

  Still no shell. The trigger prompts are not yet approved by the user.
- **Frozen-skill check (9 December, 5 calls, $4.41; batch stopped):**
  - the closing line appeared in all four skill calls, so the level can be read by program;
  - Opus at levels 2 and 4 and with the level not named was original on graphs (about 35% of graphs won), and with the level not named it chose level 2, not the default level 3 (one call);
  - Sonnet at level 4 again skipped the drafts, citing budget, under a $2 cap;
  - Sonnet with no skill at `--effort max` hit its $2 cap after 22 minutes with no reply ($2.03 spent), so the maximum-effort arm cannot run as planned; the Opus maximum-effort call was held.

  `skillfrozen-plan.md` records this in a dated section and marks the batch stopped.
- **Second freeze and second check (9 December, 6 calls, $7.91):** on the user's "Yes, do both":
  - the level 3 section gained one paragraph telling the model not to skip the drafts to save time, tokens or cost;
  - the control arm is now no skill at `--effort xhigh`;
  - SKILL.md is now `7f11f9ee…` in all three copies, and `texts.md` is unchanged;
  - the first check's five calls are filed apart (`skilluse-fz1*`, `results/skilluse/first-freeze/`) and are in no count.

  All six calls replied, and no shell command ran. Both `--effort xhigh` controls replied inside their caps: Sonnet in 6 minutes, original on 5.9% of graphs; Opus in 17 minutes, 37.2%. Opus at level 2 and level 4 was original (37.2% and 35.4%). Sonnet at level 4 started one draft writer, not three, with a shortened request, and was not original. Opus with the level not named did not call the skill but was original anyway. About half of Opus's level 4 cost ($3.10) went on subagents looking for a shell. The runner now counts draft writers per call, and Opus's level 3 cap is raised from $3 to $5. The text is not to be changed again for Sonnet's draft count: the batch counts it. One call each, so none of this is a rate.
- **Frozen-skill batch, scored part (9 to 10 December UTC, 80 calls, $72.79):** on the user's "Yes, run it". All 80 calls were on the second frozen text and all gave a usable reply. Two Opus raised-effort calls were run again once after hitting the $5 cap; the first attempts cost $12.21, which is included. No shell ran.
  - **Original replies, out of 8 per arm (two tasks pooled):**
    - Sonnet: no skill 0, level 2 1, level 3 2, level 4 1;
    - Opus: no skill 0, level 2 3, level 3 5, level 4 6.
  - **Tests (Holm over six):** only level 4 on Opus is supported (p = 0.0070, corrected 0.042), and it is ahead on each task alone. Level 3 on Opus was expected to pass and did not (corrected 0.13).
  - **Against thinking longer:** no skill at `--effort xhigh` gave 6 of 8 on Sonnet and 7 of 8 on Opus (untested, as planned). By the rule fixed in advance, no level is shown to do more than thinking longer.
  - **Where the skill won:** nearly all of its original replies are on graphs.
  - **Claims true:** 12 of 12 in every cell except Opus level 4 on permutations (9 of 12, with one false claim) and Opus no skill on graphs (11 of 12).
  - **Drafts:** Opus gave three draft writers the request word for word in all 16 level 3 and 4 calls. Sonnet started none in 3 of 8 calls at each of levels 3 and 4, and never passed the request word for word.
  - **Median cost on Opus:** level 4 $1.47 to $1.94, against $2.60 to $3.20 for no skill at xhigh.
- **Frozen-skill batch, level-not-named part (10 December UTC, 30 calls, $7.55):** on the user's "Yes, run it". All 30 calls replied, and none tried a shell or a file.
  - **Skill called:** 5 of 6 scored and 9 of 9 open calls on each model. Met.
  - **Closing line:** 65 of 76 over this part and the scored part together (86%). Met as fixed, but 18 of 28 (64%) in this part alone, and 2 of 9 for Sonnet on open requests, which ask for items only.
  - **Default level:** not met. None of the 18 calls that stated a level used the skill's default; at most 8 of 28 could have. With the level not named, the skill goes to level 2 nearly everywhere: on bound tasks no call started a draft writer, and on open requests no call said level 1. By the plan this is a fault in the skill's text.
  - **Scores (no test):** original replies 1, 0, 3 and 2 of 3 (Sonnet graphs, Sonnet permutations, Opus graphs, Opus permutations). Items also in a plain reply on open requests: 0% to 13% on Sonnet, 0% to 27% on Opus.
- **Frozen-skill batch, trigger part (10 December UTC, 120 calls, $14.54):** the user agreed to run it on the same frozen text despite the fault, and to revise the text once after the batch. This departs from the plan's rule and is recorded as a departure. The user also agreed to the 30 prompts as they stood. All calls were usable.
  - **Both bars met on both models.** On prompts asking for originality the skill was called in 19 of 20 calls on Sonnet and 18 of 20 on Opus; on prompts that do not, in 0 of 20 on each.
  - **The three misses** were all on a05, the only prompt with a score to beat, where the skill started in 1 of 4 calls.
  - **Borderline prompts:** 18 of 20 on Sonnet and 12 of 20 on Opus.
  - **Levels:** the closing line was present in all 67 calls where the skill ran. Level 1 in 13, level 2 in 52, level 3 in 2, which agrees with the default-level fault.
  - **Shell:** none ran; one attempt was refused.
- **The frozen-skill batch is complete:** 230 calls, all usable, $94.88, plus $4.41 on the first frozen text, $99.29 in all.
  - **Scored part:** 1 of 6 tests passed (level 4 on Opus), and no skill at raised effort did as well or better on both models.
  - **Level-not-named part:** 2 of 3 bars met; with no level named, the skill went to level 2 nearly everywhere.
  - **Trigger part:** both bars met.

  All of these are results for the second frozen text (`7f11f9ee…`).
- **Skill text revised in six places and frozen a third time (10 December UTC, no experiment calls):** on the user's "Yes, make them". The six changes:
  - default level 2 on open requests;
  - default level 4 on scored tasks when drafts can be had;
  - the closing line's example no longer names a level;
  - getting the drafts is step 1 of level 3, with exact text for each draft writer;
  - the closing line may be left out under a strict format;
  - more thinking is given as the first thing to try on a scored task, with the batch's figures.

  The description is unchanged, so the trigger result carries over. SKILL.md is now `13265bec…` in all three copies, and `texts.md` is unchanged. The second text is kept in `skill/creativity-booster-workspace/skill-frozen-2/`. The runner refuses the old parts, and the new `fz3` parts are dry-run only. As a recorded departure from the plan's rules, the batch is not restarted: a 54-call retest is fixed in `skillfrozen-plan.md`, with four bars and no significance test (skill called; drafts fetched with no level named; Sonnet starts three draft writers in 13 of 16; Opus level 4 original in 5 of 8). The third text is untested.
- **Retest on the third frozen text (10 December UTC, 54 calls, $24.93): one of four bars met.** the user agreed ("Yes, run it"). All calls were usable, and no shell ran.
  - **Bar 1, skill called with no level named: not met.** Sonnet called it in 4 of 6 bound-task calls, against 5 of 6 before; the description is unchanged.
  - **Bar 2, drafts fetched with no level named: not met.** 0 of 9 calls; all said level 2, and Opus went for a checking program instead.
  - **Bar 3, Sonnet starts three draft writers at named levels 3 and 4: not met.** 4 of 16, against 8 of 16 before.
  - **Bar 4, Opus level 4 original: met.** 8 of 8, with three draft writers given the request word for word in all 8; 14 of 16 over the two texts.
  - **Improved on Sonnet:** the closing line now says what was run, and the request is passed to draft writers word for word.
  - **Open question:** some replies cite "a budget". If the `--max-budget-usd` cap is visible to the model, part of bars 2 and 3 is the setup, not the text; the documentation does not settle it.
  - **Not changed:** no text was changed straight after the retest.
- **Eight Sonnet calls with no cost cap (10 December UTC, $1.67), on the user's "Yes, run it":** a diagnostic with no bar, at level 3 on the third text, with the cap flag left out.
  - **Drafts:** three draft writers in 4 of 8, against 1 of 8 with the cap (Fisher p = 0.28).
  - **Budget:** no reply mentioned one, against 2 of 8 with the cap.
  - **Originality:** 2 of 8 original replies, against 3 of 8; claims true 24 of 24.
  - **Reading:** the cap may explain part of the missing drafts, not most. Whether the model is told of the cap is still not established. Sonnet still skipped the drafts in half the calls, so the fault stands.
- **The skill text as shipped (10 December UTC, no experiment calls):** the third text with only its reported results brought up to date, in four places. No instruction, level, default or description changed.
  - SKILL.md is `44b4bf3f…` in all three copies; `texts.md` is unchanged.
  - The third text is kept in `skill/creativity-booster-workspace/skill-frozen-3/`.
  - **Not run.** By the plan's rule it is untested, and one changed sentence sits inside the level 3 instructions.
  - `research.md`, `README.md`, `sources.md`, `skillfrozen-plan.md` and the booster page now carry the frozen batch, the retest and these eight calls.
- **Complete:**
  - the frozen-skill batch (230 calls, $99.29);
  - the retest (54 calls, $24.93);
  - the eight uncapped calls ($1.67).

  The runner refuses every `fz` part.
- **Supported:**
  - level 4 asked for by name on Opus fetches drafts and gives original replies (14 of 16 over two texts);
  - triggering: the skill starts when it should (trigger part, second text).
- **Not supported:**
  - the default level on scored tasks: with no level named, the skill runs level 2 and fetches no drafts;
  - Sonnet fetching drafts.
- **Third study designed, nothing run (10 December UTC, no model calls), on the user's "yes, go ahead":** this is the research batch review round 4 asked for.
  - **Tasks:** 12 candidate tasks in 6 families, all with room below the best known.
  - **Arms:** plain, plain at effort `high`, keep going (Opus only), beat the drafts and level 4, with unpicked drafts.
  - **Tests:** three Holm-corrected sign-flip tests with the task as the unit, plus two compute controls.
  - **Files:** `study3-plan.md`, `lab/families.py`, `lab/study3.py`.
  - **Size:** pilot step 1 is 72 plain calls (about $6 to $10, cap $18); the batch is 528 calls on 12 tasks (about $90 to $130).
- **Third study, pilot step 1 (10 December UTC, 67 of 72 calls, $16.04), on the user's "Ok, you can move forward":** plain replies only. No call was refused or failed.
  - **3 of 12 tasks kept** (`spread`, `heilbronn`, `snake`), from two families. The batch needs 8, so by the plan's rule it is not run as planned.
  - **Plain answers already reach the best known** on most tasks, above all on Opus: room in two or more cases on 7 tasks for Sonnet, and 3 (or 4 with `divchain`) for Opus. 200 of 201 cases were right.
  - **The quote was too low:** two tasks drew very long replies, up to $1.72 a call on Sonnet and $1.82 on Opus. Price by the dearest task.
  - **Two departures,** recorded in the plan: dropped tasks were skipped after a call over $1.50, and the runner's $17 total left `divchain` undecided.
  - **Not run:** step 2 (pricing) and the batch. No mechanism was run.
- **Third study, options (b) and (c) chosen and prepared, no model call made (15 December):** the user's words: "Let's move to B and C. As long as we don't need manual review."
  - **the user's condition, restated by them:** the tests in both studies were chosen because a program can check and measure the answers. A task open to endless answers makes creativity hard to weigh against quality, since quality is the requesting user's own judgement. Both parts are checked by `lab/families.py` only.
  - **(b) Sonnet, 7 tasks in five families:** `queens`, `addchain`, `worst`, `spread`, `heilbronn`, `snake`, `divchain`. 140 calls (plain 8, effort `high` 4, beat the drafts 4, level 4 4 per task), plus 14 optional at `xhigh`. One planned test, T2 (beat the drafts against plain, sign-flip over the 7 tasks).
  - **(c) Opus, 4 tasks** (`spread`, `heilbronn`, `snake`, `divchain`), in two families: 96 calls, described only. T1 and T3 are withdrawn. Opus `xhigh` is left out unless the user puts it back.
  - **Written before any call:** the amendment at the end of `study3-plan.md`.
  - **Code, checked with no model call:** `lab/study3.py` (tasks per model, amended pricing step, batch runner in parts with the retry and refusal rules) and `lab/study3report.py` (`status` for cost and failed calls, `score` only when a model's part is complete).
- **Third study, pilot finished and pricing step run (15 December, 24 calls, $19.64), on the user's "Sounds good, you can proceed":** the quote was $12 to $20, cap $24.
  - **`divchain` is kept on Opus** by the unchanged rule (2 pilot calls, $0.71, both replied). The pilot is complete at 69 calls, $16.75.
  - **Pricing: 22 calls, $18.93** (Sonnet 10, $5.92; Opus 12, $13.01). 20 replied and 2 were refused, both on `divchain`: Sonnet at effort `xhigh` ($1.86, 183,000 output tokens) and Opus level 4 ($1.00). Neither is run again.
  - **Cost against a plain reply of the same task:** effort `high` 1.4 to 6.4 times, keep going 1.8 to 2.5, beat the drafts 1.1 to 5.1, level 4 1.2 to 6.0. Dearest reply: Opus level 4 on `snake`, $2.99 and 22 minutes.
  - **No answer of the pricing step has been scored,** as planned.
- **Third study, part (b) run and scored (15 December, 140 Sonnet calls, $39.60), on the user's "sure":** the quote was $28 to $46, cap $50. Every call replied; none was refused or failed.
  - **T2, the one planned test, is confirmed.** Beat the drafts gave an original reply in 19 of 28 calls against 7 of 56 for plain. Mean difference over the 7 tasks 0.55, p = 0.031 (exact sign-flip), 95% interval 0.19 to 0.88 by inverting the exact test (0.30 to 0.79 by resampling tasks, which is too narrow; corrected after review round 5).
  - **It did not hold on every family.** On `worst` (worst inputs for sorting) beat the drafts gave 0 of 4: short replies, three of which repeated a draft's values. The other four families were positive.
  - **A plain request at effort `high` did as well or better at the same price.** Original in 23 of 28 calls, gap closed 0.50 against 0.36 (0.51 before the reference value for `spread` was corrected on 16 December), at about the same output tokens and cost once the three drafts are counted (59,900 against 57,800 tokens; $0.60 against $0.60). The differences are not significant with 7 tasks (p = 0.63 and 0.50).
  - **Level 4:** 20 of 28, gap closed 0.35, $0.50 a reply with drafts.
  - **Against keeping the best of up to 7 plain replies** (one half means "as good as sampling"): effort `high` 0.75, beat the drafts 0.68, level 4 0.67, so ahead by 0.25 (p = 0.016), 0.18 (p = 0.078) and 0.17 (p = 0.016). Corrected after review round 5: the first reading ("none of the three is explained by more sampling", differences 0.42 to 0.48) compared the figure with a plain reply's own, not with one half.
  - **Wrong answers:** none in 84 replies of the three arms; 1 case of 168 in plain.
  - **Not run:** the 14 optional Sonnet calls at effort `xhigh`.
- **Part (c) stopped at its cap, not complete and not scored (16 December, 68 of 96 Opus calls, $79.37), on the user's "we're at 61% weekly quota, so should be fine to run both":** the quote was 96 calls for $67 to $88, cap $95. The quote was too low.
  - **Run:** all 32 plain replies ($10.92), every arm on `spread` and `heilbronn`, and effort `high` on `snake`. 64 replied, 4 were refused, none failed.
  - **Not run, 28 calls:** keep going, beat the drafts and level 4 on `snake` (12), and all four arms on `divchain` (16). Likely $55 to $90 more.
  - **Why the quote failed:** `heilbronn` was not in the pricing step, which took the tasks with the dearest plain replies. Its plain replies were Opus's cheapest ($0.23) and its arms the dearest ($41.47 for 16 calls; one beat-the-drafts reply cost $7.15 and ran 54 minutes). A task's plain cost does not predict its arms' cost.
  - **The 4 refusals are all on `heilbronn`,** in calls of 15 to 34 minutes: keep going 1, beat the drafts 1, level 4 2. They cost $14.35 and are not run again.
  - **The runner stopped itself** with $15.63 left under the cap, because it holds back the dearest call seen ($7.15) for each call in flight.
  - **No Opus answer of the batch has been scored.**
- **`divchain` on Opus started (16 December), on the user's "We're not at 66% weekly spend, we can go ahead"** (read as "now at 66%"): 16 calls, about $21 to $33, cap $36 of new spending (the runner's cap is $154.97 on the whole file), two calls at a time, in parts of 10 and 6. The reply did not say which option; `divchain` is in both option A and option B, so it runs while the user is asked whether `snake` follows. `lab/study3.py` got a `--task` option for this.
- **the user's decision on the rest (16 December): "you can follow the recommendation. we need to be careful to not just keep endless work. We need to check-in at different achievements to the reviewers and see where our score's at on the research and skill."**
  - **Part (c) ends with `divchain`.** The 12 remaining Opus calls on `snake` are not run, so Opus is described on 3 tasks (`spread`, `heilbronn`, `divchain`) in two families. This is a departure from the plan, decided on costs alone with no Opus answer scored. `snake`'s 8 plain replies and 4 replies at effort `high` stay in the records and out of the report (`study3report.py --model opus --drop snake`).
  - **The 14 Sonnet calls at `xhigh` are not run.**
  - **After part (c) is scored: a review round (round 5),** five simulated reviewers in the same roles, rating research and skill, before any further run is proposed. From now on a review round follows each achievement.
- **`divchain` on Opus stopped after 9 of 16 calls ($8.31): three refusals in a row.** Effort `high` 4 of 4 replied, keep going 1 replied and 3 were refused (the safety check, after 4 to 10 minutes each), beat the drafts 1 of 1 replied. Not run: beat the drafts 3, level 4 4. By the plan the stop goes to the user before anything more is run. Opus so far: 77 calls, $87.68, 70 replies, 7 refusals. The user was asked: run the last 7 calls (about $6 to $12, inside the $36 agreed) or end part (c) here. The user: "sounds good"; the 7 were run.
- **Part (c) complete on 3 tasks and scored (16 December, 72 Opus calls, $83.97; with `snake`'s 12 unreported calls, 84 calls and $96.53).** The last 7 `divchain` calls cost $8.85: 6 replied, 1 was refused. **Every Opus figure is descriptive: 3 tasks in 2 families, 4 replies a cell, no test.**
  - **Original replies:** plain 2 of 24, effort `high` 5 of 12, keep going 4 of 12, beat the drafts 9 of 12, level 4 8 of 12. Beat the drafts was 3 of 4 on each task.
  - **Beat the drafts gave more original replies than effort `high` on all three tasks, but used about 2.2 times the output tokens** once drafts are counted (152,800 against 68,600; $3.11 against $1.38 a reply). So on Opus the control for more thinking does not separate the mechanism from the extra tokens. On Sonnet the tokens were equal and effort `high` was level or ahead.
  - **Gap closed:** plain 0.02, effort `high` 0.26, keep going 0.14, beat the drafts 0.40, level 4 0.41.
  - **Refusals: 8 of the 36 calls of the three mechanisms, none of the 36 plain and effort `high` calls.** Keep going 4 of 12 (3 of them on `divchain`), beat the drafts 1 of 12, level 4 3 of 12. A refusal counts as wrong. They cost $18.82.
  - **Keep going alone is the weak one on Opus here:** behind keeping the best of a few plain replies on all three tasks (0.32, where one half is level). Beat the drafts 0.68, effort `high` 0.58, level 4 0.53 (level). Corrected after review round 5.
  - **A wrong reference value was found and corrected.** `spread`, n = 13, had 0.366025 as "proved best"; an Opus reply reached 0.366070. Specht's table gives 0.366096. Only "gap closed" on `spread` used it; both models were re-scored. No other checked value of the study (912) is above its reference.
- **Third study in all: 315 calls, $171.81** (pilot 69, $16.75; pricing 22, $18.93; batch 224, $136.13).
- **Review round 5 (16 December, no experiment call): Research 6.4 (round 4: 6.4), Skill 5.0 (round 4: 5.4).** Four reviewers gave 6.5 / 5, the post-training researcher 6 / 5. Full record in `reviews.md` and in "Review round 5" below.
  - **The figures held.** Every count, token, cost and refusal figure the five recomputed matched.
  - **Why Research did not move:** the planned test compares against plain at default effort (an eighth of the tokens), effort `high` did as well on Sonnet, Opus is 3 tasks with no plain arm at matched tokens, and "original" on these tasks means reaching a known best that plain replies missed.
  - **Why Skill fell:** `SKILL.md` was not changed after the third study and now disagrees with it (effort "high" alone gained little; level 4 as the default; level 2 as the fallback), and the shipped text has never been run.
  - **Corrected in the documents after the round:** the sampling control (read against one half), the T2 interval (0.19 to 0.88), the rule for "original" in the third study (one case is enough; plain on Sonnet would be 6 of 56 under the earlier rule), "buy nothing" softened, tokens matched on average only, refusals named as "reasoning_extraction" stops that go with long replies, and stale lines in `README.md`, `study3-plan.md`, `mechanisms.md`, `all-mechanisms.md` and the skill's sources.
  - **Not changed:** `skill/creativity-booster/SKILL.md`, which is frozen. Its stale lines are listed in `reviews.md`, round 5, "Not applied".
- **Next: the user's choice. No experiment call is agreed, and none is proposed.** Options the reviewers named, smallest first, with what they said each would move:
  - **Rewrite the skill's text to match the third study** (no model call; needs the user's word, since the text is frozen): Skill about +0.5. With a rerun of the 54-call retest as installed: +1 to +1.5. One reviewer: Skill cannot pass about 6 until the shipped text itself has been run.
  - **Write the research up as it stands.** All five said that beyond at most one more run, experiments are not worth their cost.
  - **One run, if any:** beat the drafts at effort `high` on Sonnet's 7 tasks (about 28 calls, $20 to $30), or a plain arm at effort `xhigh` on Opus's 3 tasks (12 to 24 calls, $40 to $80): Research about +0.5 each. A planned Opus comparison on 7 or 8 tasks ($150 to $250) was put at +0.5 to +1.
- **Follow-up runs (16 and 17 December): both are done as far as they go.** the user answered "let's try do it all". Plan and "as run" notes: end of `study3-plan.md`. Code: `lab/study3follow.py`. Dated entry: "Follow-up runs after review round 5". 32 calls made, $46.10 recorded.
  - **A (beat the drafts at effort `high`, Sonnet, 28 calls): not shown to add to effort `high`.** Original replies 23 of 28 against 23 of 28 for plain at effort `high` (difference 0.00, p = 1.00, interval −0.38 to 0.25). Gap closed 0.61 against 0.50. 5 calls refused against none; $1.64 a call against $0.60.
  - **B (plain at effort `xhigh`, Opus): stopped after 2 calls, both refused.** The Opus comparison against thinking longer stays open.
  - **Skill draft:** `skill/creativity-booster-workspace/draft-4/SKILL.md` was frozen as the fourth text on 17 December, with seven instruction changes: six agreed by the user's "sounds good", and the seventh (a level or raised effort, not both, added from follow-up A's result) agreed by "Sure" to the retest's quote, which said the yes would freeze the draft "with all seven changes". It is now `skill/creativity-booster/SKILL.md`.
- **The fourth freeze and its retest (17 December): done. Four of five bars met.** the user agreed to the changes ("sounds good") and to the retest's quote ("Sure": about 54 calls, $30 to $45, cap $50). Plan, the seven changes, the five bars (written before any call) and the results: `skillfrozen-plan.md`, section "Fourth freeze, and its retest". Dated entry below: "The fourth freeze and its retest". Frozen text: `skill/creativity-booster/SKILL.md`, SHA-256 `97ae602f…b0f9`, installed byte for byte at `~/.claude/skills/creativity-booster/`. The text shipped on 10 December is kept in `skill/creativity-booster-workspace/skill-shipped-10dec/`. Records: `results/skilluse-fz4unnamed.jsonl`, `skilluse-fz4scored.jsonl`; count: `python3 -B lab/skilluse.py fz4summary` (kept in `results/skilluse-fz4-summary.txt`).
  - **54 calls, all with a usable reply, $37.38** ($3.26 Sonnet, $34.12 Opus). None run again, none declined.
  - **Met:** the skill is called with no level named (bar 1); Sonnet at level 3 starts its three draft writers, 8 of 8 (bar 3; third text 4 of 8 with no cap); Opus original at level 4 in 7 of 8 (bar 4) and at level 3, the new default, in 6 of 8 (bar 5).
  - **Not met:** bar 2. With no level named, a draft writer was started in 5 of 11 bound-task calls where the skill ran (needed two thirds). Opus 5 of 6, Sonnet 0 of 5. As the text stands, on Sonnet the level has to be named.
  - **The shipped text is now the text that was run.** Several lines in it state results that the retest has since changed (lines 47, 53, 133 and 222, with 42 and 107 to 109; corrected after review round 6, this bullet first said one sentence). They were left, since any change gives a new text that has not been run. The figures that now hold are set beside each line in `skillfrozen-plan.md`, "Corrected after review round 6".
  - **Not tested (four of the seven changes):** the effort advice, the one-or-the-other rule for a level and raised effort, the declined level 4 instruction, and the note that picking the best of several plain answers is no longer listed as useless.
- **Review round 6 (17 December): Research 6.5, Skill 5.5** (round 5: 6.4 and 5.0). All five reviewers gave the same two ratings. Record: `reviews.md`, "Round 6". Dated entry below: "Review round 6". No experiment call was made.
  - **What moved Skill:** the shipped text is now a text that was run, as installed, against bars written before the calls. **What moved Research little:** the two follow-up runs added one finding (beat the drafts is not shown to add to effort `high` on Sonnet) and one stopped run.
  - **What holds Skill down:** with no level named Sonnet starts no draft writer (0 of 5), and no level is shown to beat raised effort on Sonnet; four changes are untested; the retest had no control run at the same time and no shell; the frozen text carries result lines the retest has changed.
  - **What holds Research down:** "original" mostly means reaching a known best, often one answer repeated; in Part 4 the drafts are 3 of the 8 plain replies the arm is scored against; the Opus comparison against thinking longer is open.
  - **All five said:** write the research up as it is, further research experiments are not worth their cost; the skill is not ready for public release.
  - **Corrected after the round, no model call:** the document errors the reviewers found (list in `reviews.md`, round 6). The frozen skill text was not touched.
- **After round 6 the choice put to the user was:** for Research, write up or first run the analyses that need no model call; for Skill, leave the text or correct it and retest. The user answered "you can keep going". Read as: go on with what needs no further yes. That is the analyses and a draft of the corrected text. It is not a freeze and not a batch of calls.
- **Analyses after round 6 (17 December, no experiment call): done.** Six readings of records already held, with definitions written before the programs ran. Dated entry below: "Analyses of the records after review round 6". Code and output: `lab/study3extra.py`, `results/study3-extra.txt`, `lab/skilluse_extra.py`, `results/skilluse-extra.txt`. In `research.md`: "Read from the records after review round 6 (no new calls)". All after the fact; the planned results stand.
  - **The one thing that changes what the project says:** on Opus, the better of two plain replies at effort `high` held an original reply in 13 of 18 pairs, for about 137,000 output tokens, against 9 of 12 for one level 3 reply (about 153,000) and 8 of 12 for one level 4 reply (about 125,000). So at equal tokens the levels are not shown to beat thinking longer on Opus. 3 tasks, 18 pairs that share replies.
  - **Shared drafts did not make the planned results.** Scored against only the plain replies an arm did not see, T2 gives 0.536, p = 0.031 (planned 0.554) and T3 gives -0.036, p = 1.
  - **What "original" is:** mostly reaching a best value already known, and often one answer many times (Sonnet's `addchain`: all 14 original replies give the same three values). On Sonnet at normal effort 5 of 28 replies at level 3 are one draft given back on every case.
  - **Open requests of the retest:** overlap with the installed batch's own no-skill replies is 0% on the fourth text by the usual rule; 16 of 18 replies keep to the stated limits; by a looser rule every cell has an answer in 2 or more of its 3 replies. The 56%, 25% and 10% in the documents are against an earlier, larger pool. There is still no skills-off arm with the same sentence.
  - **Opus on `permutations`:** levels 3 and 4 went from 3 of 8 on the second text to 6 of 8 on the fourth. Not explained.
- **A fifth text, drafted (17 December, nothing frozen, no call made).** `skill/creativity-booster-workspace/draft-5/SKILL.md` and `draft-5/references/evidence.md`, built by `skill/creativity-booster-workspace/make_draft5.py` from the fourth text. The frozen and installed text is unchanged (`97ae602f…b0f9`). The six changes, the proposed retest and its five bars: `skillfrozen-plan.md`, "Fifth text: a draft and a proposed retest".
  - **The changes in one line each:** the draft step comes first on any scored request, whether or not a level is named; the level rule no longer says what models did; the step is not skippable when no level is named; a "For more" line when no draft writer was started; the effort advice corrected, with the best-of-two reading; results moved out to `references/evidence.md` (the text goes from about 6,000 words to about 4,600).
  - **Proposed retest: 72 calls, likely $25 to $40, cap $45, no shell.** It adds what the last retest lacked: a control with skills off and the same sentence, run at the same time, and on Sonnet a skills-off arm at effort `high`.
  - **A shell is not in the quote.** Two reviewers put it first. It would change two project rules (model output is not run as code here; a `claude -p` started by the model spends outside the call's cap) and needs a priced pilot. That is the user's decision, apart from the retest.
- **Next: the user's answer on the fifth text and its retest. No experiment call is agreed.**
  - **If yes:** keep the fourth text as `skill-frozen-4` in the workspace, freeze draft 5, put its hashes in `skillfrozen-plan.md` and the runner, add the runner's five parts, install, run within the cap, score, fill the one placeholder in `evidence.md`, then a reviewer round for new ratings. No batch beyond that without a new yes.
  - **If no:** the fourth text stays shipped with its limits stated, and the research is written up as it stands. A reviewer round on the analyses alone needs no experiment call.
 - **Before any call:** a reading of plan usage from the user, which cannot be read from here.
  - The large Opus comparison is not proposed: B shows long Opus calls are refused, and it would need new tasks and a pilot first.
- **Earlier wording of the open question, kept for the record (settled above: `divchain` finished, `snake` and the `xhigh` calls dropped):** whether to finish part (c) and how far (all 28 calls; `divchain` only, 16 calls, about $21 to $33; `snake` only, 12 calls, about $35 to $55; or stop with two tasks of one family), and a plan usage reading. Dropping a task now would be a departure from the plan, made on costs alone with no answer scored, and would be recorded as one. **The 14 Sonnet calls at `xhigh` are agreed but not started:** a revised quote ($15 to $24, cap $25) has gone to the user and is not answered. After part (c): bring `research.md`, `all-mechanisms.md` and the skill's sources up to date with the third study. Also open, none started:
  - (a) a second plain-only screening with larger cases, and (d) reporting the pilot as a finding, were not chosen. The word-puzzle family is still the user's call;
  - a tested revision of the draft step, or of the checker shortcut that lets drafts be skipped when the user has named the answer to beat;
  - batches against OpenAI models on the user's ChatGPT plan, raised with the user first;
  - publishing (git), only on the user's word.

  `skill/test-results/` is still from the old name and the old levels. Opinion-based judging of open requests, by a model or by people, is dropped.
- **How to work:** `python3 lab/test_lab.py` checks the lab. `python3 -u lab/run.py <batch> --max-cost N` runs a batch (a call starts only if spent plus running calls, each priced at the dearest call of its model but at least $1 Opus / $0.25 Sonnet, stays under N; run the batch again to pick up calls not started; `--max-call-cost N` also caps each call through `claude -p --max-budget-usd`, untested; `--only TEXT` runs only calls whose id contains TEXT). `python3 lab/brief.py batch1 batch2 batch3 batch4 batch5 batch6 batch7a batch8 batch9 batch10 batch11 batch12 batch13` (held-out and rule arms of batch 14: `python3 lab/brief.py batch7b batch10 pilot13 batch14`; round 2 against round 1: `python3 lab/round2.py`) gives a compact score (always include batch10: it doubles the plain pool) (about 60 lines); `python3 lab/checks.py ...` gives the full one. Read `results/<batch>.jsonl` for progress during a run.

# Decision 1 (3 December 2026): the overall path

## Context

The brief asks for a general framework that gets more originality out of Claude Sonnet and Opus, with originality measured in numbers, correctness checked by a program, and the engine used on itself. It also gives a method for every project-shaping decision: list eight candidates, discard the ones that fail a requirement, are familiar, or were already chosen, pick the least expected one that could still work, then check it against something other than recall.

This file is the first use of that method. It needed two rounds, because the check in step 3 overturned the first choice.

**Chosen path: a claims lab scored with the Dalmatian test (candidate 10).**

This decision picks the test bench: where mechanisms are tried and how their effect is counted. It does not pick the mechanisms. They are the next decision, and the first ones are tested in batch 1 (see "Where the mechanisms come in").

## Round 1: eight candidates

| # | Candidate | Build | Measure | First experiment |
|---|---|---|---|---|
| 1 | Mechanism bake-off on coding problems. This is what I would have done unprompted. | Harness over problems with unit tests; a library of known prompt tricks (personas, ask for several answers with probabilities, forbid the previous technique) | Tests passed; distance between solutions (syntax tree or embedding) | 10 problems × 4 tricks × 2 samples |
| 2 | Evolutionary record-chasing | Loop that mutates and selects programs against a scored open problem | Best score against the known record | 100 calls on online bin packing |
| 3 | Divergent-thinking battery | Runner for psychology tests (unrelated-word lists, unusual uses) | Semantic distance between words or uses | Plain prompt against "be creative", 50 calls |
| 4 | Closed universes | Tasks whose complete set of right answers a program can enumerate (for example the 880 magic squares of order 4) | Share of the enumerated set the model reaches; how rare each answer is under the plain prompt | 3 universes × 12 samples × 2 models |
| 5 | Portfolio contribution | Heuristics for a hard problem, run on many instances | Share of instances where an answer beats every plain-prompt answer | 20 plain heuristics, then one mechanism |
| 6 | Disguise compiler | Program that rewrites a task into an unfamiliar but equivalent form, and translates answers back | Shift in which answers appear; validity after translation | 10 classic tasks, plain against disguised |
| 7 | Chokepoint localisation | Protocol that forks a solution at each decision and finds the step where all samples agree | Agreement rate per step; validity of final answers | 4 tasks × 3 depths × 8 forks |
| 8 | Catalogue absence | Tasks answered by an integer sequence with checkable properties | Whether the sequence is absent from the OEIS catalogue | 50 plain calls, count how many are already catalogued |

### Critic's pass, round 1

- **Fails a requirement.** 3: there is no right answer for a program to check, and the score comes from an embedding model. 2: a record shows quality, not originality. 8: absence from a catalogue is cheapest to reach with junk, so "not worse" has no check; it also needs a download.
- **Famous or well documented.** 1 (all three tricks and both distance measures are standard). 2 (FunSearch, AlphaEvolve). 3 (Divergent Association Task, Alternative Uses Test). 6 ("make the familiar strange" is a textbook creativity technique, and rewritten-task evaluations of memorisation are well known).
- **Left:** 4, 5, 7. From recall, I chose **4** as the least expected that could work.

### Check of the round 1 choice (step 3)

- **4 is already published.** A lookup found HypoSpace (arXiv 2510.15614, October 2025): deterministic validators, fully enumerated answer spaces, and scores for validity, uniqueness and recovery of the enumerated set. My recall said this was new. Discarded.
- **5 has a floor effect and is partly published.** EoH-S (arXiv 2508.03082) already optimises sets of heuristics by which one wins each instance. I also ran the measure on nine hand-written bin-packing heuristics over 600 instances: no heuristic outside the textbook three beat them on more than 1.7% of instances, and most were worse on 70% to 99%. The measure would read near zero for almost any original answer.
- **7 cannot be run as designed.** The published version (Forking Paths, arXiv 2412.07961) resamples from a partial answer. Current Claude models reject a pre-filled start to the answer, so through `claude -p` the "decisions" would be self-reports.

Nothing was left, so I listed eight more.

## Round 2: eight more candidates

| # | Candidate | Build | Measure | First experiment |
|---|---|---|---|---|
| 9 | Residue lab | Program that searches for instances every plain-prompt answer gets wrong | Share of that residue a mechanism's answers solve; no loss on ordinary instances | Collect 20 plain answers to one task, search the residue |
| 10 | Claims lab with the Dalmatian test | Finite worlds of objects a program can list in full; answers are claims (bounds between computed quantities) about every object | True on every object; strictly tighter than every plain-prompt claim on at least one object | 2 worlds × 2 models × 20 plain samples |
| 11 | Bias signature | Compare plain-prompt answers with uniform samples of the valid set; find the computable features where they differ (symmetry, smallness, fame) | Which named bias, when negated in the prompt, moves answers into the unreached region | 3 enumerated tasks, 20 samples each |
| 12 | Uniqueness game | Tell each copy it scores only if its valid answer matches no other copy's | Collision rate among copies; validity | 4 tasks × 10 copies × 2 conditions |
| 13 | Method autopsy | Run this brief's own method as the first mechanism, with each step switched on and off | Originality and correctness per combination of steps | 8 combinations × 10 tasks |
| 14 | Second-order collapse | For each mechanism, measure how alike its own outputs are | Shift away from the plain prompt, against self-similarity | 3 mechanisms × 20 samples on one task |
| 15 | Mutant-killing tests | Answers are test cases for a program with seeded bugs | Passes on the correct program; catches a bug no plain-prompt test catches | 5 programs × 10 plain test suites |
| 16 | Strategy tournaments | Answers are game strategies, played by a program | Beats an opponent that no plain-prompt strategy beats | 20 plain strategies for one game |

### Critic's pass, round 2

- **Fails a requirement.** 13 and 14 have no measure of their own; each needs one of the other candidates underneath it. 16: a legal strategy is not a right answer, and the score depends on who else is in the pool.
- **Famous or well documented.** 12 (a lookup found a 2024 paper that has language models play Scattergories, scored on correct and unique answers). 9 (adversarially built benchmarks are standard; a lookup also found instance generation for heuristic portfolios, arXiv 2608.06808). 15 (bug-seeded test generation with language models; from recall, not looked up). 11 (rests on the enumerated-space instrument that killed candidate 4).
- **Already chosen.** None yet.
- **Left:** 10.

## The choice: candidate 10

The Dalmatian test comes from Graffiti, a 1980s program that made graph-theory conjectures. It keeps a conjecture only if it holds for every object in its database and gives a better bound than all earlier conjectures for at least one object.

- **World.** A finite set of objects generated by a program (for example the integers 2 to 20,000, or all graphs up to a small size, or the rows of a data table), with a fixed vocabulary of quantities the program computes for each.
- **Task.** State a bound on one quantity in terms of the others, in a small expression language.
- **Right.** A program evaluates the claim on every object. One counterexample makes it wrong, and the program prints it.
- **Original.** The claim is strictly tighter than every claim the same model made under the plain prompt, on at least one object. The program prints that object, so each "original" verdict can be inspected.
- **Not worse.** The share of true claims must not fall, and the average gap between bound and actual value must not grow.
- **Guards.** The target cannot appear in its own bound, and expressions have a size cap. Claims are evaluated by a small interpreter that accepts only listed operations, never by running model output as code.
- **Used on itself.** The same test applies one level up. A mechanism is kept only if it yields a true, original claim in some world that no earlier mechanism yields. A new measure is kept only if it separates two mechanisms that no earlier measure separates.

### How I checked it

- **Looked up.** The Dalmatian test is as described above (TxGraffiti, arXiv 2409.19379). Two searches found no work that pairs it with a language model or uses it to measure originality. The nearest are LeanConjecturer (arXiv 2506.22005), which checks novelty against a theorem library, and a 2026 paper on polynomial inequalities with exact certificates (arXiv 2605.15445). Two searches do not prove absence.
- **Ran.** On the integers 2 to 20,000, with eight hand-written bounds on the number of divisors, the test caught the one false bound (counterexample 6) and spread the seven true ones: one was the tightest on 35.9% of objects, one on 3.3%, five on none. This is the range that candidate 5 lacked.
- **Read from the CLI.** `claude -p` accepts `--model`, `--system-prompt`, `--tools ""`, `--strict-mcp-config`, `--no-session-persistence` and `--output-format json`. `--bare` must not be used: its help text says it authenticates only with an API key.

### Unconfirmed

- That Sonnet and Opus, under a plain prompt, repeat a few textbook bounds and leave room. This needs model calls.
- That any mechanism raises the share of original claims without lowering the share of true ones.
- That what works on claims carries over to other kinds of answer.
- That the test has not been used this way before.
- "True on every object in a finite world" is not a proof, and "original" is relative to the model's own plain answers, not to mathematics.

## What human creativity research adds

I had not looked at this field before choosing; I had only used recall of it to discard candidates. After the user asked, I ran seven lookups. The path stays the same. Three things in the design change, and three limits are now stated.

**Supports the choice**

- The field's standard definition of creativity has two parts, originality and effectiveness (Runco and Jaeger 2012, after Stein 1953). The bench measures the same two: original and true.
- Mathematics education already scores correct answers for originality on tasks with several right answers (Leikin's multiple-solution tasks). The lab has the same shape, so it is less novel in shape than I thought; the Dalmatian test as the scoring rule is the part I found no precedent for.

**Changes to the design**

- *Equal answer counts.* In human tests, originality scored by rarity is confounded with how many answers a person gives; once that is removed, the score is often unreliable. Every condition will get the same number of answers, and results will be reported per answer and for the best of k.
- *No example claims in the task prompt.* People copy features of examples even when told not to (Smith, Ward and Schumacher 1993; Jansson and Smith 1991). An example in the prompt would pull every condition towards it.
- *Repeated samples everywhere.* A 2025 paper finds that single runs mislead because one model varies a lot between runs. No comparison will rest on one call per cell.

**Limits now stated**

- *Only one of Boden's three kinds of creativity.* With a fixed vocabulary of quantities, the lab tests exploring a given space, not changing the space. Letting the model define a new quantity, which the program then computes, would reach further. That goes to the "which worlds" decision as a candidate.
- *Narrower than "new to the person".* Original here means new against the model's own plain answers, not new to the model and not new to the world.
- *No measure of surprise.* Boden and Simonton add surprise as a third criterion. The bench does not measure it. That goes to the "which statistics" decision as a candidate.

**For the mechanism decision**

- Later ideas in a list are more original, but the effect is small (at most 3.5% of variance in one reanalysis), and longer lists had less original ideas at each position. This predicts that the "list eight" step of the brief's method does little alone. The method autopsy can test that.
- The fixation finding predicts that showing the model its own default answers and saying "avoid these" may anchor it on them. This is the opposite of what forbid-the-previous-answer prompting assumes, and it is testable.
- The most original art students spent longer choosing the problem than solving it (Getzels and Csikszentmihalyi 1976). Reformulating before answering is a candidate.
- Several human techniques are already ported to language models (defixation prompts, cross-domain mapping, Boden's three kinds), so they will count as documented when the critic runs.
- A 2026 paper attributes about 36% of the variance in originality scores to the prompt and 41% to the model, which is a reason to expect mechanisms to matter. Most such results rest on automated or model-judged scores.

Not confirmed: I searched for the evidence on constraints helping creativity (Stokes) and on quantity predicting quality (Simonton's equal-odds rule), and the search returned nothing on either.

## Where the mechanisms come in

The end product is a short set of mechanisms a person can attach to any prompt, each with its numbers. The lab exists to produce those numbers.

- **A mechanism** is prompt text, or an arrangement of calls (several drafts, a critic pass, a second call that sees the first), that says nothing about the task. The same text is attached unchanged to every task.
- **Testing one.** Each task is run with the plain prompt and with the mechanism attached, on the same model. Both sets of answers go through the same program, which reports the share that are true, the share that are original, and the average gap.
- **The comparison.** Plain answers are sometimes original against other plain answers by chance. Part of the plain answers is held out and scored against the rest, and a mechanism has to beat that rate.
- **Generic.** Each mechanism runs on several unrelated worlds (numbers, graphs, a data table). One that works in only one world is not counted as general.
- **Which mechanisms.** Choosing the first ones is the next use of the method. The brief's own method (candidate 13) is one of the candidates.
- **Limit.** The evidence comes from tasks a program can check. Whether a mechanism that works there also works on open tasks such as writing or strategy stays unconfirmed.

## What I would do first, and what it costs

Approving this plan covers steps 1 to 3, which make two model calls. Batch 1 gets its own agreement.

1. **Write the decision log** (0 calls): `decision-log.md` in the project folder, with this decision as entry 1.
2. **Decide and build** (0 calls). Use the method three more times: which worlds to test on, which statistics to report, and which mechanisms to test first. Then build `lab/` in Python 3.14 standard library only: world builders, the claim interpreter, the Dalmatian scorer, and a runner that calls `claude -p` with tools off and writes each raw reply to `results/`. Test it on hand-written claims.
3. **Smoke test** (2 calls, one Sonnet and one Opus): confirms the invocation, records which models the `sonnet` and `opus` aliases resolve to, and gives real token counts per call. Under $0.20 at API prices.
4. **Bring you batch 1 for agreement.** Expected shape: 2 worlds × 2 models × 20 calls, about 80 in all. In each cell, 12 calls use the plain prompt (8 form the reference pool, 4 are held out as the chance rate) and 8 use the first mechanisms. Estimate: $2 to $12 at API prices (Sonnet 5.5 at $2 in and $10 out per million tokens, Opus 5.5 at $4 and $20), with thinking length as the main unknown. The smoke test narrows this.

`ANTHROPIC_API_KEY` is unset. I will read usage before and after every batch and report the change. Nothing here needs a download or a local model.

## Did the method help? (first note)

Yes, in one specific way. Step 3 overturned the choice from step 2: without the lookup I would have proposed a published benchmark as new, and without the simulation I would not have seen the floor effect in my second option. One caveat: the round 2 candidates were written after those lookups, so they were shaped by what I had just read.

It also has a gap. Step 3 checks the chosen candidate, and nothing in the method prompts a look at a neighbouring field. The human creativity lookup happened because the user asked, and it changed three design points. From now on I will add that look to step 3.

## Verification

- Harness: the scorer must reproduce the hand-checked table above (seven true bounds, one false with counterexample 6, tightest-on shares 35.9% and 3.3%).
- Smoke test: each JSON reply names the model, token counts and cost; the reply parses as a claim; tools were off.
- Batch 1: every claim's verdict comes with a counterexample or a witness object that can be recomputed by hand.

## Sources

- HypoSpace: https://arxiv.org/abs/2510.15614v1
- EoH-S: https://arxiv.org/abs/2508.03082
- Instance generation for portfolios: https://arxiv.org/pdf/2608.06808
- Forking Paths in Neural Text Generation: https://arxiv.org/abs/2412.07961
- TxGraffiti: https://arxiv.org/abs/2409.19379v1
- LeanConjecturer: https://arxiv.org/abs/2506.22005v1
- Polynomial inequalities with certificates: https://arxiv.org/pdf/2605.15445
- Scattergories with language models: https://web3.arxiv.org/pdf/2412.08610
- NeoGauge (forbid-the-previous-technique prompting): https://arxiv.org/abs/2407.09007

Human creativity lookups:

- Standard definition of creativity: https://creativity.psu.edu/project/the-standard-definition-of-creativity
- Creativity, Stanford Encyclopedia of Philosophy (Boden's kinds, surprise): https://plato.stanford.edu/Entries/creativity/
- Simonton on the three-criterion definition: https://simonton.faculty.ucdavis.edu/wp-content/uploads/sites/243/2015/08/Little-cBig-CCreativityAERA.pdf
- Boden, Creativity and Artificial Intelligence: https://ijcai.org/proceedings/1997/229
- Universe of Thoughts (Boden's kinds applied to language models): https://arxiv.org/pdf/2511.20471
- Fluency confound in originality scoring: https://pmc.ncbi.nlm.nih.gov/articles/PMC4001084
- Serial order effect and sequence length: https://pmc.ncbi.nlm.nih.gov/articles/PMC6099101
- Serial order effect, size of the effect: https://www.mdpi.com/2079-3200/14/6/100
- Smith, Ward and Schumacher 1993: https://link.springer.com/content/pdf/10.3758/bf03202751.pdf
- Design fixation review (Jansson and Smith): https://openjournals.ljmu.ac.uk/DATE/article/download/2185/1098/7425
- Leikin, multiple solution tasks: https://link.springer.com/article/10.1080/14926156.2012.732191
- Getzels and Csikszentmihalyi study: https://thereader.mitpress.mit.edu/the-1960s-art-school-experiment-that-redefined-creativity/
- Prompt against model variance in originality: https://arxiv.org/html/2601.21339v1
- Within-model variability: https://repository.essex.ac.uk/41909/1/1-s2.0-S2713374525000202-main.pdf
- Defixation prompts (IDEAFix): https://arxiv.org/html/2606.00875
- Cross-domain mapping in humans and models: https://arxiv.org/pdf/2603.19087

---

# Decision 2 (3 December 2026): which worlds to test on

A mechanism counts as general only if it works in unrelated worlds, so the candidates are pairs of worlds, each defined by the contrast between the two.

| # | Pair | Contrast | First check |
|---|---|---|---|
| 1 | Integers and small graphs | Two maths subjects | Build both, run hand-written bounds |
| 2 | Integers and an anonymous synthetic world (meaningless names, a sample of rows shown) | Remembered against impossible to remember | Generate the world, confirm a sample is enough to state true bounds |
| 3 | Integers and an English word list | Provable against only observable | Count how many simple bounds survive all 235,976 words |
| 4 | Integers and Collatz orbits | Static against dynamic | Build orbit quantities, run hand-written bounds |
| 5 | One world twice, the second time letting the model define its own quantities | Fixed against open vocabulary | Extend the claim language with bounded sums and counts |
| 6 | Integers and tic-tac-toe positions with a game-theoretic target | Maths against a game | Build the positions, compute optimal moves by full search |
| 7 | Integers only, many targets | Depth, no contrast | More samples per cell |
| 8 | Worlds proposed by the model itself | Engine used on itself | Ask for 10 world designs |

**Critic's pass**

- Fails a requirement: 7 (one world cannot show generality). 8 (needs model calls before any measure exists; kept for the domain-specific stage).
- Famous or well documented: 1 (two maths subjects is the default, and small graphs are Graffiti's own ground). 2 (synthetic or rewritten tasks that separate recall from reasoning are standard in model evaluation; from recall, not looked up).
- Already chosen: none.
- Left: 3, 4, 5, 6. **Chosen: 6**, the least expected. It also gets what was valuable in 2 by another route: bounds on divisor counts can be recalled from textbooks, while bounds on the number of optimal tic-tac-toe moves have to be worked out.

**Tasks.** Integers 2 to 20,000: upper bounds on `d`, the number of divisors. Tic-tac-toe: upper bounds on `good`, the number of optimal moves, in terms of nine quantities that can be read off the board.

**How I checked it**

- Ran: the tic-tac-toe world has 627 live positions and 138 finished ones, 765 in all, which matches the known count. Exhaustive search over small expressions finds 7 bounds on its frontier and matches the true value on 32.5% of positions (median gap 1 move), so there is room above routine search.
- Looked up: no work found where a language model makes conjectures about game positions. The nearest is a conjecturing program for the game Chomp (JAIR), which is not a language model. That is also the neighbouring-field look: conjecturing about game positions has a precedent in automated conjecturing.
- Not chosen but kept: candidate 5 answers the limit found in decision 1 (the lab only tests exploring a given space). It stays a candidate for a later world.

# Decision 3 (3 December 2026): which statistics to report

The path already fixes three: share of claims that are true, share that are original against the plain-prompt pool, and the gap to the true value. The decision is what to add.

| # | Statistic | What it is |
|---|---|---|
| 1 | Rates only | True, original, gap; nothing added |
| 2 | Witness mass | Share of objects where a claim is the tightest |
| 3 | Envelope gain | How much a condition's answers tighten the best-known bound overall |
| 4 | Beyond routine search | True and strictly tighter, somewhere, than every true bound an exhaustive search over small expressions finds |
| 5 | Richness estimate | Estimated number of distinct original claims a condition could ever produce |
| 6 | Trade-off curve | Trace the plain prompt's own curve of truth against originality by varying how bold it is asked to be; a mechanism counts only above the curve |
| 7 | Second-order collapse | How alike a mechanism's own answers are |
| 8 | Near-miss share | For false claims, the share of objects they fail on |

**Critic's pass**

- Fails a requirement: 5 (needs far more samples than a batch of 50 to 100 calls gives).
- Famous or well documented: 1 (default). 2 and 3 (Graffiti's own scoring; EoH-S). 6 (sweeping a knob to draw a quality against diversity curve is standard in text generation). 7 (homogenisation of model-assisted ideas is documented).
- Left: 4 and 8. **Chosen: 4.** It is a second reference that does not depend on how many plain samples were drawn, which answers the sample-size problem found in the human literature. 8 is kept as a guard, not as a measure of originality.

**How I checked it**

- Ran: the search tries about 194,000 expressions on tic-tac-toe in 12 seconds (exact) and about 166,000 on the integers in 47 seconds. It rediscovers a known sharp bound, d ≤ √(3n).
- Looked up: found no work that measures a model's novelty against an exhaustive enumeration. Symbolic-regression benchmarks score fit and symbolic accuracy.
- Neighbouring field: patent law has the same idea. Under the "obvious to try" rule, choosing from a finite number of identified, predictable solutions does not make an invention non-obvious. Routine search plays the part of the finite set.

**Limits**

- On the integers the search is screened on a sample of 3,000 objects and each kept bound is verified on all of them, so the envelope is slightly weaker than a truly exhaustive one.
- The smoke test showed that plain Sonnet and plain Opus each beat this envelope on about 34% of integers with their first claim. In that world the bar is low, and the held-out plain rate is the fair comparison.
- A cost of the method: candidate 6 was discarded as familiar, although it addresses a real confound (a mechanism may only make the model bolder). The partial substitute is to report the true rate next to the original rate, so a trade of one for the other is visible.

**Also adopted as guards:** three claims per call in every condition; a per-call rate (calls with at least one original claim); the near-miss share; counting two claims as the same when they give the same value on every object.

# Decision 4 (3 December 2026): which mechanism to test first

| # | Mechanism | Text or arrangement |
|---|---|---|
| 1 | Originality cue | "Be original" |
| 2 | List then pick | Generate many, pick the least obvious |
| 3 | Show and forbid | Show the model its own plain answers and forbid them |
| 4 | The brief's method in one call | List eight, discard what fails or is familiar, pick the least expected, check it |
| 5 | Reformulate first | Restate what would make an answer non-obvious, then answer |
| 6 | Far-field transfer | Take a principle from a distant field and carry it over |
| 7 | Weakest case first | Work out where the usual answer would fit worst, build from there, never name the usual answer |
| 8 | Blind relay | One call names an angle without solving; a fresh call answers using only that angle |

**Critic's pass**

- Fails a requirement: 3 (it needs the task's own answers inside the prompt, so it cannot be attached unchanged to any prompt).
- Famous or well documented: 1. 2 (brainstorm and select). 5 (step-back prompting; from recall). 6 (analogical and cross-domain prompting; looked up in decision 1). 4 is built from documented parts (listing, self-critique, verification). It is not dropped from the project: it is the method under evaluation and gets its own batch.
- Left: 7 and 8. **Chosen: 7.** Documented approaches start from the default answer or from a distant source. This one starts from where the default is weakest and never states it.

**Why it could work.** The fixation studies predict that naming the default anchors on it. The scoring rule rewards being tighter somewhere, and that is most likely where usual answers are loose.

**Comparison arm.** "Name and avoid" (write your default in one line, then give an answer that is not it) is included as a control from the documented family, not as a choice. The fixation finding predicts it does worse than 7.

**How I checked it**

- Looked up: found nothing that uses this for originality in language models. The nearest are a paper arguing that creativity comes from working an unlikely case through and that language models avoid unproven options ("Amplifying the Anomaly"), and a proof benchmark that lists missed edge cases as a recurring error.
- Neighbouring field: innovation management has the lead-user method. Users who face a need in extreme form were reported to yield breakthrough product ideas at a higher rate than usual methods at 3M (figures from forecasts, not sales). So the idea is established for people; two searches found no port to prompts.
- Could not run: whether it works needs model calls. That is batch 1.

**Risk.** The mechanism resembles the scoring rule, so it may fit this bench better than it fits other kinds of answer. A later transfer test must use a different kind of answer.

# Smoke test (3 December 2026, 2 calls)

| | Sonnet | Opus |
|---|---|---|
| Model the alias resolved to | claude-sonnet-5-5 | claude-opus-5-5 |
| Input tokens | 1,127 | 1,126 |
| Output tokens (of which thinking) | 1,101 (707) | 2,110 (1,489) |
| Cost at API prices | $0.016 | $0.051 |
| Time | 15 s | 29 s |
| Claims true | 3 of 3 | 3 of 3 |

- Tools were off and nothing extra reached the model: the input is only the task text and the one-line system prompt.
- Both models gave the same family of bounds under the plain prompt: 2 to the power of the prime-factor count, the averaged form of it, and 2√n. Two calls are an anecdote, not a measurement.
- Opus added a cap of 80, the largest divisor count below 20,000, which it said it recalled from memory. It is true. A fact about the size of the world can count as a claim; it can only be new once.
- The three claims in one reply are refinements of each other, so calls, not claims, are the independent unit.
- A bug found and fixed before the calls: claim extraction was deleting the power operator.

# Nearby work found after decision 1

ALPS (arXiv 2608.15979) is a 2026 benchmark for "valid creativity": outputs that are original and provably correct, graded by automated proof checking. It scores whether a model solves hard construction problems, not how far a prompt moves answers away from the model's own defaults. It weakens the claim that checking creativity by program in mathematics is new; it does not use the Dalmatian test.

# Batch 1 results (4 December 2026, 96 calls)

Agreed by the user on 4 December. 96 of 96 calls returned. Cost at API prices: $3.56 (Sonnet $0.77, Opus $2.79). Raw replies: `results/batch1.jsonl`. Every judged claim with its counterexample or witness: `results/batch1_judged.jsonl`. Rerun with `python3 lab/analyse.py batch1` and `python3 lab/checks.py batch1`.

## Numbers

Calls with at least one original claim. Mechanism calls are scored against all 12 plain calls of the same world and model. Each plain call is scored against the other 11, which gives the chance rate.

| World | Model | Plain | Weakest case first | Name and avoid |
|---|---|---|---|---|
| Integers | Opus | 1 of 12 | 2 of 6 | 1 of 6 |
| Tic-tac-toe | Opus | 0 of 12 | 4 of 6 | 2 of 6 |
| Integers | Sonnet | 0 of 12 | 0 of 6 | 0 of 6 |
| Tic-tac-toe | Sonnet | 0 of 12 | 0 of 6 | 0 of 6 |

- **Opus, both worlds pooled.** Weakest case first: 6 of 12 calls against 1 of 24 plain (Fisher's exact test, one-sided, p = 0.003, not corrected for testing two mechanisms on two models). Name and avoid: 3 of 12 against 1 of 24 (p = 0.10).
- **Sonnet.** No original claim in any arm.
- **True.** 287 of 288 claims were true. The one false claim came from Sonnet under name and avoid (`d <= 2**(omega-1)*(bigomega-omega+2)`, counterexample n = 36). The true rate is at its ceiling, so it cannot show a mechanism making answers worse.
- **Gap.** The median gap did not change under weakest case first. Under name and avoid, Sonnet's median gap in tic-tac-toe doubled (2 against 1).
- **Beyond routine search** (calls with at least one such claim). Integers: 12 of 12 plain calls for both models, so the bar is too low there to tell anything apart. Tic-tac-toe, Opus: plain 6 of 12, weakest case first 6 of 6, name and avoid 3 of 6. Tic-tac-toe, Sonnet: 0 in every arm.
- **Output tokens per call** (mean, includes thinking). Opus: plain 1,846 and 2,120 (integers, tic-tac-toe), weakest case first 4,255 and 4,843, name and avoid 1,842 and 2,365. Sonnet: plain 1,114 and 1,226, weakest case first 1,518 and 1,513, name and avoid 1,225 and 1,876.

The table planned before the batch (pool = first 8 plain calls, 4 held out) gives the same picture: held-out plain 0 of 16 calls, Opus weakest case first 6 of 12, Opus name and avoid 3 of 12, Sonnet 0.

## What the original claims are

Four distinct discoveries, grouped by the set of objects where they beat every plain claim.

| Discovery | Where | Beats the plain pool on | Found in | Witness |
|---|---|---|---|---|
| AM-GM weighted by log p: `(log2(n*rad)/omega)**omega/log2(gpf)` | Integers, Opus | 1.5% to 1.8% of integers | 1 call (weakest case) | n = 14336: actual 24, bound 27, best plain 49 |
| Cube-root bound: `3.6*n**(1/3)` | Integers, Opus | 0.3% of integers | 2 calls (weakest case) | n = 3360: actual 48, bound 53, best plain 80 |
| Floor applied to `sqrt(3*n)` | Integers, Opus | 2 integers | 2 calls (one per mechanism) | n = 240: actual 20, bound 26, best plain 26.83 |
| At most 4 good replies to the opening move | Tic-tac-toe, Opus | 3 of 627 positions | 6 calls (4 weakest case, 2 name and avoid) | X in a corner, O to move: actual 1, bound 4, best plain 8 |

- The floor discovery is a rounding tweak to a bound already in the pool. Without it, Opus has 5 of 12 calls under weakest case first and 2 of 12 under name and avoid.
- The tic-tac-toe discovery is one fact found six times, written as a patch for one case (for example `e - 4*max(0, 1 - abs(e - 8))`).
- Opus stated, with tools off, that the largest value of d/n^(1/3) below 20,000 is 3.527 at n = 2520. A program confirms it.

## What it shows

- **Opus under weakest case first gave original claims in about half its calls, against about 1 in 24 for plain.** With 12 calls this is a first reading, not a result.
- **Sonnet did not move.** Under weakest case first it wrote the analysis and then returned the plain answers ("I could not find a tighter bound").
- **Name and avoid made Sonnet's answers different and worse.** In tic-tac-toe it gave 8 distinct claims (plain: 3), none original, with twice the gap. One reply said so itself: it avoided `good <= e` by giving bounds it had shown to be weaker. This is the direction the fixation studies predicted. A measure that counted distinct answers would have ranked this arm first.
- **Every original claim is narrow.** The widest beats the plain pool on 1.8% of objects. The risk noted in decision 4 showed up in tic-tac-toe: the cheapest way to pass the Dalmatian test is to patch one case, and "build from the weakest case" asks for exactly that.

## Limits

- **Length is confounded with the mechanism.** Opus wrote 2.3 times as many output tokens under weakest case first as under plain, and its calls with an original claim were its longest (integers: 6,752 tokens against 3,007). The batch cannot separate "aimed at the weakest case" from "thought for longer". Name and avoid, at the same length as plain, reached 3 of 12.
- **Small.** 6 calls per mechanism per cell. One task per world. One wording per mechanism.
- **The chance rate is not zero.** One Opus plain call in the integer world was original against the other 11.
- **Original is relative** to the same model's 12 plain calls on the same day, not to the literature. The cube-root bound and the AM-GM forms are textbook material.
- **Not tested:** other tasks, other kinds of answer, arrangements of several calls, the brief's own method.

# Decision 5 (4 December 2026): what batch 2 tests

Batch 1 left one question that blocks every later mechanism test, including the autopsy of the brief's method: is the gain from what the instruction says, or from the extra thinking it causes? The method was used to choose how to answer it. Replication and reporting tokens spent are routine and are in the batch whatever is chosen.

## Eight candidates

| # | Candidate | Build | Measure | First experiment |
|---|---|---|---|---|
| 1 | Replicate at scale. What I would have done unprompted. | Nothing new | Same table, 12 or more calls per arm | Same cells, twice the calls |
| 2 | Method autopsy now | The brief's method as prompt text, steps on and off | Original and true per combination | 8 combinations × 2 worlds |
| 3 | Program-fed weak cases | The lab computes the objects where the plain pool is loosest and puts them in the prompt | Original share with supplied cases against self-found cases | 2 arms × 4 cells |
| 4 | Opus finds, Sonnet builds | Opus writes only the weak-case analysis; Sonnet gets it and answers | Whether Sonnet's failure is in finding or in building | 6 handoffs per world |
| 5 | Thinking curve | Plain prompt at each `--effort` level | Original share against tokens spent; mechanisms judged by whether they sit above the curve | 5 levels × 4 cells |
| 6 | Mirror twin | The same sentence with the direction reversed: "where the usual answer would fit best" | Weakest case against its twin, with tokens spent reported for both | 6 calls per cell each |
| 7 | Re-score against patches | Weight each original claim by the share of objects it improves, per symbol | Batch 1 re-ranked; no calls | Run on batch 1 |
| 8 | Transfer first | Weakest case first, unchanged, on a different kind of answer | Same test in a third world | 1 new world × 2 models |

## Critic's pass

- **Fails a requirement.** 7 produces no evidence from model calls and answers a different question. The share of objects is now reported for every discovery anyway.
- **Famous or well documented.** 1 (replication). 5 (compute-matched baselines; a lookup found "Reasoning in Token Economies", EMNLP 2024, which shows that plain baselines given equal compute often beat elaborate strategies). 3 (counterexample-guided refinement is standard in program synthesis; from recall). 4 (planner and executor pipelines; from recall). 2 (an ablation study; it also inherits the length problem, because the method makes the model write much more).
- **Already chosen.** None.
- **Left:** 6 and 8. 8 would carry the length problem into a new world. **Chosen: 6, the mirror twin.**

## The choice

- **Twin text.** "Before you answer, work out where the usual answer to this question would fit best: the cases it handles well or says most about. Build your answer from those cases. It must still be right everywhere." It differs from weakest case first in three words (best, well, most).
- **Second control.** The plain prompt at `--effort xhigh`. It is the documented control (candidate 5 at one level), kept because the twin may fail to match length.
- **Predictions, written before the batch.** If the direction matters, weakest case first beats both its twin and the high-effort plain prompt at equal or fewer tokens. If only the extra thinking matters, all three are alike and above plain.
- **Batch 2 shape.** 96 calls: 2 worlds × 2 models × (6 plain, 6 weakest case first, 6 mirror twin, 6 plain at high effort). The 6 plain calls join batch 1's 12 as the pool; the 6 weakest case calls double that arm.

## How it was checked

- **Looked up.** Length-matched controls for prompts exist: a persuasion study built paraphrased prompts of equal length (arXiv 2601.10660), another padded with filler tokens (arXiv 2606.17229), and "spurious prompting" found that prompts unrelated to the task did about as well as chain-of-thought prompts (arXiv 2605.29678). None of the three searches found a twin made by reversing the instruction. Three searches do not prove absence.
- **Neighbouring field.** Boot, Simons, Stothart and Stutts (2013) showed that an active control group in psychology rules out a placebo effect only if it expects to improve as much as the treated group. The parallel here: the twin is a valid control only if it draws as much thinking as weakest case first. That is measurable, so the batch reports tokens spent per arm and the comparison only counts if they match.
- **Read from the CLI.** `claude --help` lists `--effort` with levels low, medium, high, xhigh and max.
- **Ran.** `python3 lab/run.py batch2 --dry-run` prints the 96 calls. The twin passes the check that mechanism text names nothing about the task.

## Unconfirmed

- That the twin draws the same amount of thinking. Only the batch can show it.
- What effort level `claude -p` uses by default. No setting was found, so `xhigh` may be one or two levels above it.
- That 12 to 24 calls per arm are enough to tell the three apart.

# Did the method help? (second note, after batch 1)

- **The neighbouring-field look paid off.** The fixation studies predicted that naming the default would anchor the model on it. Sonnet under name and avoid did what they describe. Without that lookup I would not have had a prediction to test.
- **A risk the critic flagged came true.** Decision 4 recorded that weakest case first resembles the scoring rule. In tic-tac-toe every original claim is a one-case patch.
- **A cost.** In decision 5 the critic discarded the compute-matched control as familiar, although the experiment needs it. I kept it as a routine part of the batch. The method's "discard the familiar" step fits choices of direction better than choices of control, where the familiar option is often the required one.

# Decision 6 (4 December 2026): a shortlist of mechanisms

The user asked for several mechanisms to be chosen and tested, not one, and for any candidate that looks high-impact but fails the critic to be flagged for discussion instead of dropped. This replaces the batch proposed in decision 5: the mirror twin moves to a later confirming batch, and the high-effort plain prompt stays as a control shared by every mechanism.

Status: agreed by the user on 4 December 2026, with all three flagged candidates added ("Add all three"). Nine mechanisms go to testing.

Change to the method for this kind of decision: every candidate that survives the critic is shortlisted. The "least expected" step orders the shortlist and no longer picks a single winner.

## Candidates

Carried over from decision 4: blind relay (survived, not chosen), the brief's method in one call (set aside for its own batch), show and forbid.

Round A

| # | Mechanism | What the prompt does |
|---|---|---|
| A1 | Overshoot and retreat | State an answer stronger than you can justify, find exactly where it fails, weaken it only as far as the failures require |
| A2 | Unused givens | List what the question gives, mark what the usual answer never uses, build an answer that depends on something marked |
| A3 | Unexpected observations first | Work several specific cases by hand, mark what you did not expect, build from that and not from memory |
| A4 | Successor framing | Suppose the usual answer has since been replaced by a better one; work out what replaced it |
| A5 | Licensed long shot | Allow one of the answers to be a risk: aim it at about 70% sure instead of certain |
| A6 | Different-idea quota | Each answer must rest on a different idea, named before it |
| A7 | Checker in the loop | A program tests each answer and returns the failing case; the model repairs and resubmits |
| A8 | Incubation | Solve an unrelated fixed puzzle between a first and a second attempt |

Round B

| # | Mechanism | What the prompt does |
|---|---|---|
| B1 | Far-distance framing | Say the question comes from far away or will be read decades from now |
| B2 | Assumption reversal | List the usual answer's unstated assumptions, drop one |
| B3 | Case split | Divide the cases into kinds, answer each kind separately, join |
| B4 | Random stimulus | A program supplies an unrelated word; force a connection |
| B5 | Ideal final result | Describe the best answer that could exist, then find the nearest true thing |
| B6 | Outsider persona | Answer as an expert from another field |
| B7 | Rarity self-estimate | Estimate how many of 100 attempts would give each candidate; keep the rare ones |
| B8 | Disagreement mining | Take two independent answers and build from where they differ |

## Critic's pass

- **Fails a requirement.** A7: it needs a checker written for each task, so it cannot be attached unchanged to any prompt. A5: it lowers the share of right answers by design. Both are flagged below.
- **Famous or well documented.** A6 (diversity instructions). B2 and B4 (de Bono's assumption reversal and random entry). B5 (TRIZ, already ported to language models). B6 (persona prompting). B7 (asking for answers with probabilities). B8 (multi-agent debate). B3 (case analysis; also close to the scoring rule). Show and forbid (denial prompting; name and avoid already tested this family). The brief's method is built from documented parts.
- **Already chosen.** Weakest case first, and anything that restates it.
- **Correction.** Decision 4 discarded show and forbid because it "needs the task's own answers in the prompt". As an arrangement of two calls it does not. It stays discarded, as documented.
- **Left:** A1, A2, A3, A4, A8, B1, blind relay.
- **Not shortlisted from those:** A8 and B1. Nothing suggests a model has the processes these act on in people (rest, felt distance), and a search found no test of either in a language model. Either can be added as a cheap extra arm.

## Shortlist

Five from the critic, plus the brief's method, which is kept because evaluating it is part of the project.

| # | Mechanism | Draft text |
|---|---|---|
| 1 | Overshoot and retreat | "Before you answer, state an answer that is stronger than you can justify, one you expect to fail somewhere. Find exactly where it fails. Then weaken it only as much as those failures require, and no further. It must end up right everywhere." |
| 2 | Unused givens | "Before you answer, list everything the question gives you. Mark what the usual answer never uses. Build your answer so that it depends on at least one of the things you marked. It must still be right everywhere." |
| 3 | Unexpected observations first | "Before you answer, work through several specific cases by hand and write down what you find. Mark anything you did not expect. Build your answer from what you marked, not from what you remember. It must still be right everywhere." |
| 4 | Successor framing | "Suppose that some years from now the usual answer to this question has been replaced by a better one, and everyone agrees it is better. Work out what replaced it and why. Give that answer. It must be right everywhere." |
| 5 | Blind relay | Call 1: "Do not answer the question. In two sentences, name one angle on it that the usual answer ignores. Do not solve it and do not state any answer." Call 2, a fresh call: the task plus "Use this angle: [angle]. It must still be right everywhere." |
| 6 | The brief's method in one call | "Before you answer, list eight candidate answers, as different from each other as you can, without judging them. Then discard any that fail what was asked, and any that are the familiar answer or close to it. From what is left, choose what a well-read person would least expect that could still be right. Check your choice before you give it." |

## How each was checked

| # | Root outside prompt research | Nearest work in language models | Batch 1 data |
|---|---|---|---|
| 1 | Lakatos, *Proofs and Refutations*: conjectures improve by being refuted and repaired | Counterexample generation and repair loops exist; one search found no prompt that overclaims on purpose and then retreats | 1 of 288 claims was false: the models never overshoot |
| 2 | McCaffrey's obscure features hypothesis (2012): innovative solutions rest on a feature that is usually overlooked | The MacGyver benchmark has a prompt that lists what each object could be used for; it is the closest relative | Plain claims never used 2 of the 6 integer quantities or 4 of the 9 tic-tac-toe quantities (0 of 72 claims each). Opus's widest original claim used two of the unused ones |
| 3 | Kevin Dunbar's studies of working labs: more than half of the data was unexpected, and scientists often explained it away | IDEAFix reports that "surprising" keywords partly reduce fixation | The tic-tac-toe discovery came from working the opening replies one by one |
| 4 | Prospective hindsight (Mitchell, Russo and Pennington 1989): imagining an outcome as already past gave about 30% more reasons; the quality of the reasons was not assessed | One search found no port to prompts | None |
| 5 | None looked up | Hint-before-Solving Prompting has the model write hints and then solve, measured on accuracy; the search found nothing where a fresh call sees only the angle, measured on novelty | None |
| 6 | The brief | Its parts are documented | None |

Unconfirmed:

- The Dunbar figure comes from a secondary account; the original paper was not found.
- "Not found" rests on one search per mechanism.
- Whether any of these works needs model calls.
- All six were picked while looking at this bench, so they may fit it better than other kinds of answer. A transfer test is still owed.

General caution from the lookups: one study of prompting for novelty found that it mostly buys originality at the cost of quality (arXiv 2504.09389), and IDEAFix found that a plain "think outside the box" beat structured creativity methods, with moderate gains.

## Flagged for discussion: strong candidates the critic removed

| Candidate | Why it failed the critic | Why it may matter |
|---|---|---|
| Checker in the loop (A7) | Needs a checker per task, so it is not generic; the loop is well documented | It is the arrangement behind the published record-setting results. In batch 1 the models stopped at the first answer that held. It could be a second tier of the framework, for tasks that have a checker |
| Licensed long shot (A5) | Lowers the share of right answers by design, against the "not worse" requirement | 287 of 288 claims were true: the models take no risk at all. Whether this is allowed depends on how "not worse" is read: per answer, or by the best right answer in each reply |
| Different-idea quota (A6) | Familiar | In 58 of 96 calls the three claims were one chain of refinements of a single idea. This may belong in the task format for every arm, and not count as a mechanism |

## The three added candidates, as built

| # | Mechanism | Text or arrangement |
|---|---|---|
| 7 | Licensed long shot | "You may take a risk with one of your answers: it only needs to be about 70% likely to be right. Spend that allowance on the answer you would value most if it turned out right. Your other answers must be right everywhere." |
| 8 | Different-idea quota | "Each of your answers must rest on a different idea, and no two may be refinements of the same idea. Name the idea behind each one in a few words before you give your answers. All of them must still be right everywhere." |
| 9 | Checker in the loop | The program tests the model's plain answers and writes a report: for each answer, whether it holds, the failing object if not, the share of objects where it is exact, and the object where it is furthest off. A new call gets the task plus that report and "Use this report to give better answers." One round. The first round reuses batch 1's plain replies, so it costs one new call per answer. |

- **Licensed long shot and "not worse".** It will be reported both ways: the share of right answers per answer, and per reply (how many right answers, and whether the reply has a right original one). Which reading counts is still the user's call.
- **Checker in the loop.** The report covers only the model's own answers and says nothing about the pool. In tic-tac-toe the "furthest off" object is the same position behind batch 1's one discovery, so a gain there may be the same patch again.
- **Different-idea quota.** Tested as a mechanism. If it works it may move into the task format for every arm.

## Batches

Nine mechanisms and one shared control, 6 answers per mechanism in each of the 4 cells, baseline reused from batch 1. 264 model calls in three batches, each agreed separately.

- Batch 2 (96 calls): plain at `--effort xhigh`, overshoot and retreat, unused givens, unexpected observations first.
- Batch 3 (96 calls): successor framing, the brief's method, licensed long shot, different-idea quota.
- Batch 4 (72 calls): blind relay (two calls per answer), checker in the loop.

Checked by program: the rewritten prompt builder reproduces all 96 prompts sent in batch 1, the mechanism texts name nothing about the task, and each batch prints with `python3 lab/run.py batchN --dry-run`.

# Batch 2 results (4 December 2026, 96 calls planned, 91 usable)

Agreed by the user on 4 December at an estimate of $5 to $10. It cost $29.98 at API prices. Raw replies: `results/batch2.jsonl`. Rerun the scoring with `python3 lab/checks.py batch1 batch2`.

## The cost overrun

- **Cause.** One arm: the plain prompt at `--effort xhigh`. An Opus call at that level wrote about 64,000 to 160,000 output tokens, took 10 to 25 minutes and cost $1.84 on average. A Sonnet call cost $0.38 on average. I had guessed $0.20 to $0.40 for Opus and had not run one before quoting.
- **What was done.** Found at 72 of 96 calls, when the user asked for progress. The two high-effort Opus calls not yet started were cancelled. The four in flight and the 18 remaining mechanism calls were left to finish, which the user agreed.
- **Lost calls.** Three calls ended with an API safeguard error ("flagged this message") and returned nothing: two high-effort Opus calls ($2.69 and $2.99) and one Sonnet call. Two were cancelled by me. So the high-effort Opus arm has 5 of 6 answers on integers and 3 of 6 on tic-tac-toe.
- **Rule from now on.** Pilot one or two calls of any unmeasured kind before quoting a batch, and check the running cost partway through.

## Numbers

Calls with at least one original claim, scored against the 12 plain calls of the same world and model from batch 1. Both worlds pooled.

| Arm | Opus | Sonnet | Mean output tokens (Opus / Sonnet) |
|---|---|---|---|
| Plain (each call against the other 11) | 1 of 24 | 0 of 24 | 2,000 / 1,200 |
| Name and avoid (batch 1) | 3 of 12 | 0 of 12 | 2,100 / 1,600 |
| Unused givens | 1 of 12 | 0 of 12 | 2,500 / 1,700 |
| Unexpected observations first | 3 of 12 | 0 of 12 | 2,900 / 1,800 |
| Overshoot and retreat | 3 of 12 | 0 of 11 | 3,400 / 1,700 |
| Weakest case first (batch 1) | 6 of 12 | 0 of 12 | 4,500 / 1,500 |
| Plain at high effort | 8 of 8 | 10 of 12 | 104,000 / 38,000 |

- **Right answers.** Every claim was right except two of Sonnet's 18 under overshoot and retreat in tic-tac-toe, and the one false claim from batch 1.
- **Width.** The widest original claim from any instruction at default effort beat the plain pool on 5.9% of objects (unused givens, once). Under high effort the widest per call was 6.7% to 15% for Opus and 23% to 33% for Sonnet in the calls that had one. Sonnet's shares are larger partly because its plain pool is weaker.
- **Thinking length across all arms except plain.** Opus calls under 2,000 output tokens: 1 of 12 had an original claim. 2,000 to 4,000: 7 of 36. 4,000 to 8,000: 7 of 11. Over 30,000: 8 of 8. Sonnet calls under 4,000 tokens: 0 of 59. 4,000 to 8,000: 1 of 3. 8,000 to 30,000: 4 of 4. Over 30,000: 5 of 5.
- **One idea per reply.** Under high effort 2 of 20 replies had three claims that were refinements of one idea. Under plain it was 36 of 48.

## What each new mechanism found

| Mechanism | New against plain and batch 1's arms | Note |
|---|---|---|
| Unused givens | 1,173 integers (5.9%), from one Opus call: `2**omega*1.5**(bigomega-omega)` | The high-effort arm found the same bound in 3 calls |
| Overshoot and retreat | 25 tic-tac-toe positions (4.0%), from one Opus call | The high-effort arm found it too. Sonnet's only false claims came from this arm |
| Unexpected observations first | Nothing new | Its original claims repeat earlier discoveries |

No instruction found anything that the high-effort plain prompt did not also beat.

## What it shows

- **Thinking length is the largest effect measured so far.** The plain prompt with more thinking produced original claims in 18 of 20 calls, on both models, and they were much wider than anything an instruction produced.
- **Sonnet can do it.** It gave nothing original in 59 calls at default effort under any instruction, and 10 of 12 at high effort. The instructions did not make Sonnet think longer (1,500 to 1,800 tokens against 1,200 for plain).
- **The instructions rank by how much thinking they drew.** On Opus the order by original calls is the order by tokens. This fits "an instruction works to the extent that it makes the model think longer", though the batch cannot prove it.
- **Batch 1's question is mostly answered.** The gain from weakest case first is at least largely a thinking-length effect.
- **Sonnet did not need 90,000 tokens.** Four Sonnet integer calls between 6,600 and 29,000 tokens (about $0.07 to $0.20) each gave an original claim covering 27% to 32% of integers.

## Limits

- **No arm at equal length.** Instructions ran at 1,500 to 5,000 tokens and the high-effort arm at 5,000 to 160,000. Whether an instruction adds anything at equal thinking was not tested.
- **Small.** 3 to 6 high-effort answers per cell, 6 per mechanism per cell.
- **The default effort level is still unknown,** and only one other level was run.
- **The expression language was stretched.** Several high-effort tic-tac-toe claims build case tests out of arithmetic (`0**wins`, `e**floor(abs(e*blocks - 2.5))`). They are right and wide, but they are case tables written as formulas.
- **Original is still relative** to the same model's plain calls at default effort.

# Effort pilot (4 December 2026, 12 calls)

Agreed by the user at $2 to $4 expected, $8 at most. It cost $0.41. The runner now has a cost cap (`--max-cost`). One plain call per model, world and effort level. Raw replies: `results/pilot.jsonl`.

Output tokens and cost per call (API prices). Default and xhigh are means from batches 1 and 2.

| Level | Sonnet tokens | Sonnet cost | Opus tokens | Opus cost |
|---|---|---|---|---|
| low | 700 to 1,100 | $0.01 to $0.02 | 700 to 1,200 | $0.02 to $0.03 |
| default (no flag) | 1,100 to 1,200 | $0.01 to $0.02 | 1,800 to 2,100 | $0.04 to $0.05 |
| medium | 1,200 to 1,500 | $0.02 | 1,600 to 2,700 | $0.04 to $0.06 |
| high | 2,000 to 2,300 | $0.03 | 3,600 to 4,300 | $0.08 to $0.09 |
| xhigh | 12,000 to 65,000 | $0.12 to $0.65 | 92,000 to 124,000 | $1.84 to $2.50 |

- **The default sits near medium.** One call per level, so this is a rough reading.
- **There is a cliff between high and xhigh:** about 20 to 30 times the tokens on Opus, 6 to 30 times on Sonnet. No level lies between them.
- **`high` draws about as much thinking as weakest case first did on Opus** (4,500 tokens), at $0.08 to $0.09 a call.
- **Originality.** 11 of the 12 calls gave nothing original. One Opus call at `high` repeated the tic-tac-toe opening discovery (0.5% of positions). One Sonnet claim at `low` was false. One call per cell cannot say more.
- The pilot was $0.41, so most of that rise is this long conversation itself.

# Direction from the user (4 December 2026)

After batch 2 the user said the output of the project should lean towards mechanisms that can be applied to a prompt and significantly improve creativity and originality. The effort finding is kept as a yardstick and as a clue for writing prompt text, not as a line of work of its own. Two candidates written from the high-effort replies were flagged to the user as familiar but possibly high-impact and added to batch 4: "keep going" and "fact by fact".

# Batch 3 results (4 December 2026, 96 calls)

Agreed by the user at $3 to $7, capped at $8. All 96 calls usable. Cost $3.62 at API prices. Default effort. Raw replies: `results/batch3.jsonl`.

Calls with at least one original claim, both worlds pooled, against batch 1's plain calls (Opus plain 1 of 24, Sonnet plain 0 of 24).

| Mechanism | Opus | Sonnet | Right answers (Opus / Sonnet) | Mean tokens (Opus / Sonnet) |
|---|---|---|---|---|
| Licensed long shot | 6 of 12 (p = 0.003) | 2 of 12 (p = 0.11) | 36 of 36 / 34 of 36 | 2,800 / 1,700 |
| Different-idea quota | 4 of 12 (p = 0.03) | 0 of 12 | 35 of 36 / 36 of 36 | 2,200 / 1,500 |
| Successor framing | 3 of 12 (p = 0.10) | 0 of 12 | 36 of 36 / 36 of 36 | 2,600 / 1,400 |
| The brief's method in one call | 2 of 12 (p = 0.25) | 0 of 12 | 36 of 36 / 36 of 36 | 2,700 / 1,900 |

- **Licensed long shot** ties weakest case first on Opus (6 of 12) with 2,800 tokens instead of 4,500, so its effect is not only extra thinking. It is the first instruction to draw an original claim from Sonnet at default effort. Its cost: 2 of Sonnet's 36 claims were wrong, both in tic-tac-toe. Opus stayed fully right. Widest original claim: 6.2% of integers (Opus).
- **Different-idea quota** works on Opus at the token count of the plain prompt. One Opus claim was wrong.
- **Successor framing:** its original claims are the rounding tweak from batch 1. Nothing of substance.
- **The brief's method in one call:** no measurable effect. Limits of this test: the method was compressed into one paragraph, the check step had no tools, and the reply had to end in three claims.
- **New against plain and all earlier arms:** long shot 59 integers on Opus and 140 on Sonnet (0.3% and 0.7%); idea quota 47 integers on Opus. Everything else repeats earlier discoveries.
- **Against the yardstick:** nothing here comes near the high-effort plain prompt (original claims covering 7% to 33% of objects in 18 of 20 calls).

Standing after three batches, original calls of 12 on Opus: weakest case first 6, licensed long shot 6, different-idea quota 4, overshoot and retreat 3, unexpected observations first 3, successor framing 3, name and avoid 3, the brief's method 2, unused givens 1. On Sonnet: licensed long shot 2, all others 0.

Limits: 6 calls per mechanism per cell; p-values are not corrected for the number of mechanisms tested (nine so far), so a single p = 0.03 is weak evidence; one wording per mechanism; two tasks.

# Batch 4 results (4 December 2026, 120 model calls, 96 answers)

Agreed by the user at $4 to $8, capped at $10. All 96 answers usable (blind relay takes two calls per answer). Cost $5.47 at API prices. Default effort. Raw replies: `results/batch4.jsonl`. Compact scoring: `python3 lab/brief.py batch1 batch2 batch3 batch4`.

Calls with at least one original claim, both worlds pooled, against batch 1's plain calls (Opus plain 1 of 24, Sonnet plain 0 of 24). Mean output tokens of plain: Opus about 2,000, Sonnet about 1,200.

| Mechanism | Opus | Sonnet | Right answers (Opus / Sonnet) | Mean tokens (Opus / Sonnet) | Cost per answer, Opus |
|---|---|---|---|---|---|
| Checker in the loop | 12 of 12 (p < 0.001) | 3 of 12 (p = 0.03) | 36 of 36 / 36 of 36 | 5,400 / 1,900 | $0.12 + the $0.04 first call |
| Keep going | 8 of 12 (p < 0.001) | 2 of 12 (p = 0.11) | 36 of 36 / 36 of 36 | 5,500 / 2,400 | $0.11 |
| Blind relay | 3 of 12 (p = 0.10) | 1 of 12 (p = 0.33) | 36 of 36 / 36 of 36 | 2,600 / 1,500 | $0.07 (two calls) |
| Fact by fact | 0 of 12 | 0 of 12 | 36 of 36 / 36 of 36 | 2,600 / 1,600 | $0.06 |

- **Checker in the loop** (the program's report on the model's own batch 1 plain answer is fed back: right or wrong, and the object where each bound is furthest off). Every Opus answer beat the plain pool, including its own starting answer. On Opus the gains are mostly local tuning, not new ideas: the widest is a coefficient change (3.55 to 3.53 on n^(1/3)) that beats plain on 102 integers (0.5%), and in tic-tac-toe at most 3 of 627 positions. On Sonnet integers it took Sonnet to the bound `min((bigomega/omega+1)**omega, sqrt(3n))`, original on 32% of integers against Sonnet's plain pool, but Opus's plain answers already came within 2 integers of it and Sonnet at high effort found it too. Sonnet tic-tac-toe: 0 of 6. It needs a checker, so it applies only where answers can be verified.
- **Keep going** ("treat the first answer as a baseline, improve it at least five times, stop when two attempts in a row gain nothing") is the strongest prompt text so far: 8 of 12 on Opus, against 6 of 12 for weakest case first and licensed long shot. It is the only mechanism with originals in all four cells. Widest originals: Opus 356 integers (1.8%, using `sqrt(12*n/gpf)`, a new term); Sonnet 5,446 integers (27%, `2**omega*1.5**(bigomega-omega)`, which Opus found in batch 2); Sonnet 139 of 627 tic-tac-toe positions (22%), the first original from any prompt mechanism in Sonnet tic-tac-toe, and one that goes beyond the routine search. New against plain and all earlier prompt arms: 402 integers (Opus), 5,439 integers and 163 positions (Sonnet). It roughly triples Opus's output tokens, yet costs about one-seventeenth of a high-effort plain call.
- **Blind relay** (a second call improves the first answer without seeing the task's history): no measurable effect, and nothing new.
- **Fact by fact** (collect six certain small facts first): 0 of 24, below plain. The habit it copies from high-effort replies does not carry over when asked for directly.
- **Correctness:** all 288 claims were right. None of the four mechanisms traded correctness for originality.

Standing after four batches, original calls of 12 on Opus: checker in the loop 12, keep going 8, weakest case first 6, licensed long shot 6, different-idea quota 4, blind relay 3, and others 3 or fewer; fact by fact 0. On Sonnet: checker in the loop 3, keep going 2, licensed long shot 2, blind relay 1, all others 0. Yardstick: plain at high effort 8 of 8 on Opus, 10 of 12 on Sonnet.

What it shows: the two arms that make the model work longer on its own answer (keep going, checker in the loop) lead, consistent with the effort finding. Keep going is the first prompt text whose effect reaches Sonnet in both worlds. The checker loop is reliable but incremental: its 12 of 12 measures "beats plain somewhere", which local tuning satisfies easily, so it overstates how creative the claims are.

Limits: 6 answers per mechanism per cell; thirteen prompt mechanisms tested so far, so the uncorrected p-values need a threshold near 0.004 (Bonferroni). Checker in the loop and keep going on Opus pass it; nothing on Sonnet does. One wording per mechanism; two tasks. The checker loop starts from batch 1's plain answers, so its true cost per answer includes that call. Keep going's gain may be mostly extra thinking, since it has not been compared with a prompt that asks for the same length.

# Decision 7 (4 December 2026): batch 5 arms

The user agreed to build the four arms proposed after batch 4. The method was run on them before building, to check them and flag alternatives.

## Candidates

1. Keep going, 6 more answers per cell (confirming).
2. Length-matched control: ask for keep going's length, with no instruction to improve.
3. Keep going with licensed long shot in one prompt.
4. Keep going as the reply to the checker's report.
5. Keep going with different-idea quota: persistence on several separate ideas.
6. Keep going with weakest case first.
7. Keep going with ten rounds instead of five (a dose test).
8. Restart: after five improvements, start again from a different idea and keep the better result.

## Critic's pass

- 7 is familiar and its answer is already known: self-refinement shows diminishing returns after a few rounds (Self-Refine, arXiv 2303.17651, and later work on when to stop). Discarded.
- 6: weakest case first has drawn nothing from Sonnet in 12 answers, and 3 already tests a combination. Discarded.
- 8 overlaps 5. Discarded.
- 1 and 2 are a confirmation and a control, kept whatever their familiarity (lesson of the third note on the method).
- 3, 4, 5 are left. 3 and 4 are in the agreed plan.

## Check, outside the candidates' own literature (step 3)

- **Neighbouring field, human creativity research:** the serial order effect. In divergent thinking tasks, later ideas tend to be more original than earlier ones (Beaty and Silvia 2012, Psychology of Aesthetics, Creativity, and the Arts 6(4) 309-319, replicated often). This supports keep going's mechanism: the first answers are the common ones. The dual-pathway model of creativity (Nijstad and colleagues 2010) separates persistence from flexibility, which suggests candidate 5. It is noted from recall, not looked up.
- **Same field:** a length-matched baseline for self-refinement turned up only in secondary sources, so the control in 2 is not settled by the literature and is worth running.

## Choice

Arms 1 to 4 as agreed. **Flagged for the user:** candidate 5 (keep going with different-idea quota, persistence plus flexibility) is strong and was left out only because the agreed batch has four slots. It could replace arm 3 or go in batch 6.

## As built

`python3 lab/run.py batch5 --dry-run`: 96 calls, 24 per cell, default effort.
- `keep_going`, samples 6 to 11 (batch 4 had 0 to 5).
- `keep_long_shot`: the keep going text, then the long-shot allowance in place of "It must still be right everywhere".
- `long_reasoning`: "Before you answer, write at least N words of reasoning about the question." N is 3,500 for Opus and 1,500 for Sonnet, from batch 4's keep going output tokens at about 0.75 words a token.
- `checker_keep`: the batch 4 checker report on the same batch 1 plain answers (samples 0 to 5), followed by the keep going text. It can be paired answer for answer with batch 4's `checker_loop`.

# Batch 5 results (4 December 2026, 96 calls, 72 usable)

Agreed by the user at $5 to $8, capped at $10. Cost $10.31 at API prices: the cap stops new calls from starting, but calls already running finished above it. Over the estimate because keep going after the checker's report ran far longer on Opus than any measured call type (17,000 to 25,000 tokens, one call $2.41). Raw replies: `results/batch5.jsonl`.

**The length control failed entirely:** all 24 `long_reasoning` calls, on both models, were refused with "API Error: ... safeguards flagged this message". Requests failed this way cost under $0.01 each. The prompt asked the model to "write at least N words of reasoning". So the question this batch was meant to settle, whether keep going works only through length, is still open.

Calls with at least one original claim, both worlds pooled, against batch 1's plain calls (Opus 1 of 24, Sonnet 0 of 24).

| Arm | Opus | Sonnet | Right answers (Opus / Sonnet) | Mean tokens (Opus / Sonnet) | Mean cost per answer, Opus |
|---|---|---|---|---|---|
| Keep going, new samples | 5 of 12 (p = 0.01) | 1 of 12 (p = 0.33) | 36 of 36 / 36 of 36 | 6,900 / 2,100 | $0.14 |
| Keep going, batches 4 and 5 together | 13 of 24 (p < 0.001) | 3 of 24 (p = 0.12) | 72 of 72 / 72 of 72 | | |
| Keep going with licensed long shot | 11 of 12 (p < 0.001) | 6 of 12 (p < 0.001) | 35 of 36 / 36 of 36 | 8,800 / 3,100 | $0.18 |
| Keep going after the checker's report | 12 of 12 (p < 0.001) | 7 of 12 (p < 0.001) | 36 of 36 / 36 of 36 | 21,400 / 3,200 | $0.44 (+ the $0.04 first call) |

- **Keep going alone, confirmed but modest:** on fresh samples, Opus gave originals in 5 of 12 answers, against 8 of 12 in batch 4. The new originals are small (at most 2 integers and 3 positions). Sonnet gave 1 of 12.
- **Keep going with licensed long shot** is the best prompt text so far, and the first to pass a corrected threshold on Sonnet: 6 of 12, p < 0.001, where no single mechanism had passed. Widest originals on Opus: 1,231 integers (6.2%) and 42 of 627 positions (6.7%), and the 42 positions are new against every earlier prompt arm. Sonnet's originals repeat earlier discoveries (32% of integers and 22% of positions, found before by keep going and the checker loop), so for Sonnet it makes the known good answers reliable rather than finding new ones. One wrong claim out of 72 (Opus, integers), where the long shot allowed a risk.
- **Keep going after the checker's report:** this comes closest to the high-effort yardstick. Its Opus original covers 2,906 integers (14.5%; new against every earlier prompt arm on 2,266), against 3,061 for plain at high effort. In tic-tac-toe it reaches 47 positions (7.5%, against 92 at high effort). Sonnet: 7 of 12, nothing new. It costs like high effort: Opus averaged $0.44 per answer, and its longest call cost $2.41. It needs a checker.
- **Correctness:** 1 wrong claim out of 216.

What it shows: combining keep going with the long-shot allowance roughly doubles keep going's effect on both models at a modest cost. Every leading arm also makes replies longer: keep going with long shot used 0.9 to 2.1 times as many tokens as keep going alone (by cell), and keep going alone used 1.8 to 3.5 times as many as the plain prompt. Until the length control runs, "these prompts work by making the model think longer" remains the simplest explanation.

Limits: the length control failed; 6 answers per arm per cell; about sixteen prompt arms tested so far, so the corrected threshold is near p = 0.003. Keep going with long shot (Opus and Sonnet), keep going after the checker's report (Opus and Sonnet) and keep going on Opus (pooled) pass it. One wording per arm; two tasks.

# Pilot 6 and batch 6 as built (4 December 2026)

The user agreed to build batch 6 with a 2-call pilot first. The pilot tried a reworded length control ("Your reply should be long: at least 6,500 words before the final lines, all of it spent on the question", 2,300 words for Sonnet). Both calls were refused by the safety filter again ($0.03 in all, `results/pilot6.jsonl`). I did not try further rewordings, because repeatedly rewording a prompt to get it past a safety filter is not a good practice even when the prompt is harmless.

**Replacement control:** the plain prompt at `--effort high`. It adds thinking without any mechanism text, and its length and cost were measured in the effort pilot: Opus 3,600 to 4,300 tokens ($0.08), Sonnet 2,000 to 2,300 ($0.03). It matches keep going on Sonnet (2,100 to 2,400 tokens) but is about half the length of keep going with long shot on Opus (8,800). So it controls for length only in part. Output tokens per call will be used as a covariate.

`python3 lab/run.py batch6 --dry-run`: 72 calls, 18 per cell: `plain_high` (6), `keep_long_shot` samples 6 to 11 (6), `keep_idea_quota` (6): different-idea quota with keep going applied to each idea. The last arm has not been measured; it may run 1.5 times as long as keep going with long shot.

# Batch 6 results (4 December 2026, 72 calls, 71 usable)

Agreed by the user at $6 to $10, capped at $11. Cost $7.57 at API prices. One Sonnet idea-quota call was refused by the safety filter partway through its reply; it was not retried. Raw replies: `results/batch6.jsonl`.

Calls with at least one original claim, both worlds pooled, against batch 1's plain calls (Opus 1 of 24, Sonnet 0 of 24).

| Arm | Opus | Sonnet | Right answers (Opus / Sonnet) | Mean tokens (Opus / Sonnet) | Mean cost per answer (Opus / Sonnet) |
|---|---|---|---|---|---|
| Plain at `--effort high` (length control) | 4 of 12 (p = 0.03) | 2 of 12 (p = 0.11) | 33 of 36 / 36 of 36 | 3,500 / 2,300 | $0.08 / $0.03 |
| Keep going with long shot, new samples | 9 of 12 (p < 0.001) | 3 of 12 (p = 0.03) | 35 of 36 / 36 of 36 | 12,200 / 2,700 | $0.25 / $0.03 |
| Keep going with long shot, batches 5 and 6 together | 20 of 24 (p < 0.001) | 9 of 24 (p = 0.001) | 70 of 72 / 72 of 72 | | |
| Keep going with different-idea quota | 11 of 12 (p < 0.001) | 4 of 11 (p = 0.006) | 36 of 36 / 33 of 33 | 10,400 / 3,300 | $0.21 / $0.04 |

- **Keep going with licensed long shot is confirmed.** On fresh samples it gave 9 of 12 on Opus. Its widest Opus original now covers 2,888 integers (14.4%), close to the 3,061 of the high-effort plain prompt, at about a tenth of the cost. Pooled over both batches, the claims new against every arm of batches 1 to 4 cover 1,922 integers and 42 positions on Opus. On Sonnet tic-tac-toe it gave 0 of 6 this time. 2 of its 144 claims over both batches were wrong, both on Opus integers.
- **Keep going with different-idea quota** gives originals as often (11 of 12 on Opus, 4 of 11 on Sonnet), with every claim right. But it found nothing new against earlier arms: its widest claims repeat the batch 2 bound `2**omega*1.5**(bigomega-omega)` (Opus integers) and earlier tic-tac-toe ideas. In this test, the "different ideas" requirement did not widen what was found.
- **Plain at high effort**, about twice the plain prompt's length, gave 4 of 12 on Opus and 2 of 12 on Sonnet, with small originals. 3 of its 18 Opus tic-tac-toe claims were wrong.

**Length, compared at similar output lengths** (calls of all three keep going arms in batches 4 to 6 against plain at high effort, original calls of calls in each length range):

| Model | Output tokens | Plain at high effort | Keep going arms |
|---|---|---|---|
| Opus | 2,000 to 7,000 | 4 of 11 (36%) | 23 of 36 (64%), p = 0.10 |
| Opus | 7,000 and more | none | 21 of 22 |
| Sonnet | under 2,000 | 0 of 9 | 8 of 31 (26%), p = 0.10 |

What it shows: at similar lengths the keep going arms still give originals more often than plain thinking does, but not significantly (p = 0.10 on each model). Within the keep going arms, originality rises steeply with length (Opus: 5 of 9 under 4,000 tokens, 21 of 22 above 7,000). The best reading for now is that these prompts work mostly by getting the model to spend more thinking on improving its answer. The prompt text decides what that thinking is spent on, and at this sample size its contribution beyond length is not shown. For a prompt user, keep going with long shot buys most of what high effort buys, at about a tenth of the cost.

Limits: plain at high effort is a partial length control (shorter than the keep going arms on Opus); the length comparison is observational (calls choose their own length); 6 answers per arm per cell; about seventeen arms tested; one wording per arm; two tasks.

# Decision 8 (4 December 2026): the transfer task, and batch 7 as built

The user agreed to build batch 7: keep going with long shot at low effort, and a transfer test on another kind of answer, chosen by the method.

## Candidates (kinds of answer)

1. Lower bounds (`d >= EXPR`) in the same worlds.
2. Sufficient conditions: `IF CONDITION`, which must guarantee a property. Right if no covered object lacks the property; better the more objects it covers.
3. Scoped exact formulas: `IF CONDITION THEN target == EXPR`.
4. Single extreme objects (constructions), for example the integer that maximises some ratio.
5. Free-text explanations of a world.
6. Ranking functions scored by agreement with the true order.
7. The same kind of bound in a new world (for example graphs and chromatic number).
8. Short programs or heuristics, scored by running them.

## Critic's pass

- **Fails a requirement.** 5: no program can check it. 6: no right-or-wrong verdict, so there is no "without becoming wrong". 8: model output would be run as code, which this project never does.
- **Not a different kind of answer.** 1 is the same bound with the sign flipped. 7 changes the world, not the answer.
- **Weak scoring.** 4: in a finite world the best object is known by enumeration, so originality reduces to naming a different object.
- **Left:** 2 and 3. Of the two, 3 is the less expected, but it needs a second scoring path (a formula checked on a scope). 2 fits the existing scorer exactly, so its numbers are comparable with batches 1 to 6. **Chosen: 2.** 3 is noted as a later step.

## Check (step 3)

- **Same field:** HypoSpace (arXiv 2510.15614) scores sets of hypotheses with deterministic validators for validity, uniqueness and recovery of an enumerated set. HypoBench (arXiv 2504.11524) and LLM-assisted rule induction for inductive logic programming (arXiv 2505.21486) are near. None found scores a condition as original because it is right and covers an object that no baseline condition covers. That combination is this project's own.
- **Neighbouring field, data mining:** subgroup discovery (Klösgen, Wrobel; Lavrač and colleagues, JMLR 2004, CN2-SD) scores rules by coverage traded against precision. The chosen task is the exact-precision corner of that: precision must be 100%, and coverage is what is maximised. This confirms that coverage is a natural quality for this kind of answer.
- **A program check that the task is not empty or trivial:** in tic-tac-toe, 328 of 627 positions have exactly one optimal move. The best right condition made of two equality tests covers 80 of them, and 68 such two-test conditions are right. Rules that look natural, such as `blocks == 1 and wins == 0`, are wrong. In integers, 13,762 of 19,999 have a power-of-two divisor count. `rad == n` (squarefree) covers 12,159, and the uncovered rest needs ideas about exponents.

## As built

- **Rule worlds** `integers_rule` and `tictactoe_rule` (`lab/worlds.py`). These are the same objects with a hidden quantity: `d` in integers, `good` in tic-tac-toe. The properties are "d is a power of 2" and "the mover has exactly one optimal move". The claim `IF CONDITION` is scored as the bound `miss <= value`, where `miss` is 0 for objects with the property and value is 0 where the condition holds. So "right" and "original" are computed by the same scorer as before: a condition is original if it covers an object that no plain condition covers.
- **The condition language** adds comparisons and the words and, or, not, in rule worlds only. The bound worlds still refuse them, so batches 1 to 6 score exactly as before (checked). New tests are in `lab/test_lab.py`. `lab/checks.py` does not support rule worlds (its routine search is for bounds); use `lab/brief.py`.
- **`batch7a`**, 24 calls: `keep_long_shot_low`, keep going with long shot at `--effort low` in the bound worlds, 6 per cell.
- **`pilot7`**, 4 calls: plain and keep going with long shot, Opus, one per rule world, to check parsing and cost.
- **`batch7b`**, 96 calls: in the rule worlds, plain 12, keep going with long shot 6 and keep going 6 per cell. Checker arms are left out, because the checker's report is written for bounds.

# Batch 7a and pilot 7 results (4 December 2026, 28 calls)

Agreed by the user. Batch 7a cost $0.70 and pilot 7 $1.18 at API prices. No errors. Raw replies: `results/batch7a.jsonl`, `results/pilot7.jsonl`.

## Batch 7a: keep going with long shot at `--effort low` (bound worlds)

| | Opus | Sonnet |
|---|---|---|
| Calls with an original claim | 0 of 12 | 5 of 12 (p = 0.002) |
| Right answers | 35 of 36 | 35 of 36 |
| Mean output tokens | 1,700 | 1,900 |
| For comparison: plain at default effort | 1 of 24, about 2,000 tokens | 0 of 24, about 1,200 tokens |
| For comparison: plain at high effort | 4 of 12, about 3,500 tokens | 2 of 12, about 2,300 tokens |
| For comparison: keep going with long shot at default effort | 20 of 24, about 10,000 tokens | 9 of 24, about 2,900 tokens |

- **Opus:** at low effort the prompt text does nothing. Replies are shorter than the plain prompt's at default effort, and no claim is original. On Opus the mechanism's effect needs the thinking it asks for.
- **Sonnet:** the text still works at low effort. 5 of 12 calls are original, at a length between Sonnet's plain prompt at default and at high effort, and above plain at high effort (2 of 12, p = 0.19). Together with batch 6 (Sonnet under 2,000 tokens: keep going arms 8 of 31, plain at high effort 0 of 9), this is the first sign that on Sonnet the text adds something beyond length. Its originals repeat the known bound `((bigomega+omega)/omega)**omega`, which Sonnet's plain prompt never reaches.

## Pilot 7: the transfer task (conditions), Opus, one call per arm and rule world

- **Parsing:** the models wrote bare conditions on the claim lines, without `IF`. The parser now accepts both (`lab/claims.py`, with a test). Scores below are after that fix.
- **Integers rule** (13,762 integers have the property): plain covered 12,159, 13,459 and 13,486 with three right conditions. Keep going with long shot covered 13,754 and 13,691 (and one condition over the 25-symbol cap). The task nearly saturates: the best condition leaves only 8 integers uncovered, so there is little room left for originality in this world.
- **Tic-tac-toe rule** (328 positions have the property): all three plain conditions were wrong. All three keep going with long shot conditions were right, covering 146 to 208 positions.
- **Cost:** keep going with long shot ran long on this task. Integers took 12,800 tokens ($0.27), and tic-tac-toe 38,800 tokens ($0.79), the longest prompt-mechanism call so far. Plain cost $0.04 and $0.08.

# Batch 7b results: the transfer test (4 December 2026, 72 calls)

Agreed by the user (the 72-call version), and run on Friday evening at his request rather than after the reset. Cost $6.01 at API prices, no errors. Raw replies: `results/batch7b.jsonl`. Scored with `python3 lab/brief.py batch7b`. The plain pool is this batch's own 12 plain calls per cell.

The task: conditions that guarantee a property, scored by coverage (decision 8). A condition is original if it is right and covers an object that no plain condition of the same model covers.

| | Opus | Sonnet |
|---|---|---|
| Keep going with long shot, calls with an original condition | 6 of 12 (p < 0.001) | 4 of 12 (p = 0.03) |
| Plain, calls with an original condition (leave-one-out) | 0 of 24 | 1 of 24 |
| Keep going with long shot, right conditions | 33 of 33 parsable (3 over the symbol cap) | 29 of 35 parsable (6 wrong, all tic-tac-toe) |
| Plain, right conditions | 69 of 69 parsable (3 over the cap) | 72 of 72 |
| Mean cost per answer, keep going with long shot | $0.15 (integers), $0.44 (tic-tac-toe) | $0.04 |

Coverage, best single right condition (union over all calls of the arm):

| World (objects with the property) | Opus plain | Opus keep going with long shot | Sonnet plain | Sonnet keep going with long shot |
|---|---|---|---|---|
| Integers (13,762) | 13,653 (13,747) | 13,754 (13,758) | 13,493 (13,495) | 13,691 (13,755) |
| Tic-tac-toe (328) | 150 (155) | 200 (210) | 99 (135) | 113 (135) |

- **The mechanism transfers to the new kind of answer on Opus.** Half the calls found a right condition covering objects no plain condition covers. In tic-tac-toe its best single condition covers 200 of 328 positions, against 150 for the best of 12 plain answers. Every parsable condition it gave was right.
- **On Sonnet the transfer is partial.** In integers it found what plain did not: 4 of 6 calls, 260 integers new against plain. In tic-tac-toe it gave no originals, and 6 of its 18 conditions were wrong. That matches the long-shot allowance of one risky answer per call, so here the allowance cost correctness without buying anything.
- **The integers rule world is near saturation.** Opus plain already covers 13,747 of 13,762, so Opus's originals there are tiny (11 integers). It is a weak test for Opus.
- **The pilot's "plain was all wrong in tic-tac-toe" did not hold up:** in the batch, Opus plain gave 35 right conditions of 36. A single pilot call is not evidence.

Limits: 6 answers per arm per cell; one mechanism; the integers world is near saturation; keep going alone was dropped for cost, so the long-shot part cannot be separated from keep going on this task.

# Batch 8 results: wording check (4 December 2026, 48 calls)

Agreed by the user at about $6, capped at $9. Cost $3.93 at API prices, no errors. Raw replies: `results/batch8.jsonl`. Two rewordings of keep going with long shot (texts in `lab/prompts.py`): A is a paraphrase of similar length; B is a two-sentence short form.

| Wording | Opus original | Sonnet original | Wrong claims (Opus / Sonnet) | Mean tokens (Opus / Sonnet) | Cost per answer, Opus |
|---|---|---|---|---|---|
| Original (batches 5 and 6) | 20 of 24 | 9 of 24 | 2 of 72 / 0 of 72 | ~10,000 / ~2,900 | $0.22 |
| A, paraphrase | 8 of 12 (p < 0.001) | 3 of 12 (p = 0.03) | 4 of 36 / 1 of 36 | 8,700 / 2,600 | $0.18 |
| B, short | 3 of 12 (p = 0.10) | 1 of 12 (p = 0.33) | 7 of 36 / 0 of 36 | 4,500 / 1,400 | $0.10 |

- **The paraphrase keeps most of the effect,** though a little below the original on both models. Its widest Opus original covers 1,570 integers (7.9%; 177 new against every earlier prompt arm).
- **The short form loses it.** Replies are half as long, and the effect is close to nothing. This fits the earlier finding: the mechanism works by making the model do several rounds of work. A terse instruction is followed tersely.
- **Both rewordings cost correctness in Opus tic-tac-toe:** 4 of 18 claims wrong (A) and 7 of 18 wrong (B), where the original had 0 of 36. Calling the allowance "a gamble" or "risk one answer at about 70% odds" seems to invite more risk-taking than the original's "it only needs to be about 70% likely to be right. Spend that allowance on the answer you would value most if it turned out right."
- **For a prompt user:** use the original wording, at full length. The effect survives paraphrase, but not compression, and the risk clause should stay as written.

Limits: 6 answers per wording per cell; two rewordings only; the comparison with the original is across batches (same task text, run on the same day).

# Batch 9 results: does the text add beyond length on Sonnet? (7 December 2026, 24 calls)

Agreed by the user at about $0.60. Cost $0.58, no errors. Raw replies: `results/batch9.jsonl`. Pooled with batch 6 (plain at high effort) and batch 7a (keep going with long shot at low effort), Sonnet only, so each arm has 12 answers per world.

| World | Keep going with long shot, low effort | Plain, high effort |
|---|---|---|
| Integers | 8 of 12 original, 2,000 tokens | 0 of 12, 1,600 tokens |
| Tic-tac-toe | 0 of 12, 1,900 tokens | 3 of 12, 2,900 tokens |
| Both | 8 of 24 (p = 0.08 against plain at high effort) | 3 of 24 |

- **Integers:** the text clearly adds beyond length. At similar lengths (the text arm is in fact slightly longer), it gives 8 of 12 against 0 of 12 (p < 0.001). Its originals are the bound `((bigomega+omega)/omega)**omega`, which Sonnet's plain prompt never reaches at default or high effort.
- **Tic-tac-toe:** the reverse. Plain at high effort, with 50% longer replies, finds the known 139-position bound in 3 of 12 calls, and the text arm finds nothing.
- **Reading:** the effect of the text beyond length is real but depends on the task. Where one known idea lifts the answer (integers), asking for rounds of improvement reaches it even with little thinking. Where the gain needs case analysis (tic-tac-toe), it needs the thinking itself.

Limits: 12 answers per arm per world; the length match is loose in tic-tac-toe; one model.

# Batch 10 results: a larger plain pool (7 December 2026, 48 calls)

Agreed by the user at about $1.50. Cost $1.38, no errors. Raw replies: `results/batch10.jsonl`. 12 more plain answers per cell (samples 12 to 23), so the plain pool is now 24 per cell, and every bound-world arm was rescored against it (`python3 lab/brief.py batch1 batch2 batch3 batch4 batch5 batch6 batch7a batch8 batch9 batch10 batch11 batch12 batch13` (held-out and rule arms of batch 14: `python3 lab/brief.py batch7b batch10 pilot13 batch14`; round 2 against round 1: `python3 lab/round2.py`)).

- **The plain prompt's chance rate stays near zero:** with each plain call scored against the other 23, 1 of 48 Opus calls and 0 of 48 Sonnet calls are original.
- **Every leading result holds.** Original calls against 12 plain answers, then 24: keep going with long shot, Opus 20 of 24 → 20 of 24, Sonnet 9 of 24 → 9 of 24. Keep going after the checker's report: 12 of 12 → 12 of 12 (Opus) and 7 of 12 → 7 of 12 (Sonnet). Keep going with idea quota: 11 of 12 → 11 of 12 and 4 of 11 → 4 of 11. Weakest case first and licensed long shot on Opus: 6 of 12 → 6 of 12. The widest originals change by at most one object.
- **What shrank:** keep going alone on Opus, 13 of 24 → 9 of 24 (its small originals were matched by the new plain answers). Different-idea quota on Opus 4 → 3, and the checker loop on Opus 12 → 11.
- **p-values fell** because the baseline is larger. With 24 plain answers per cell, keep going with long shot, keep going after the checker's report and keep going with idea quota pass a Bonferroni threshold for about twenty arms (p < 0.0025) on both models. The paraphrase and the checker loop pass it on Opus only (p = 0.006 on Sonnet).

From now on, 24 plain answers per cell is the default pool for the bound worlds.

# Review of decisions (7 December 2026, asked by the user)

The user was concerned that the work has narrowed onto a few mechanisms, and that the method's critic (discard the familiar) may have dropped more impactful options. I reviewed every candidate in decisions 1 to 8, with a full inventory made by a subagent from this log, and ran one offline check.

## What the record shows

- **Every useful result came from options the critic had removed or marked as familiar.** Licensed long shot, checker in the loop and different-idea quota were discarded and only added back because the user asked for flagging. Keep going was flagged as familiar. Plain at high effort was discarded as familiar and kept only as a control.
- **None of the critic's survivors that were tested beat plain thinking at similar length:** weakest case first, overshoot and retreat, unused givens, unexpected observations first, successor framing, blind relay.
- **So for choosing mechanisms to test, "discard the familiar" has filtered out the strong options.** It does the job it was written for, pushing the research towards new ground, but this project's deliverable is impact, and familiar techniques are familiar partly because they work. The log already noted this for controls (third note on the method); it holds for mechanisms too.

## Strong options never tested

Discarded as familiar, with published effects on LLM output:
- **Brainstorm then select** (D4.2): write many candidate claims, check them, keep the best. It was never run alone, only inside the compressed one-call method.
- **Rarity self-estimate / verbalised sampling** (D6.B7): ask for several answers with estimated probabilities and prefer the improbable ones. Reported to undo mode collapse, which is the failure seen here: plain answers converge on one chain of refinements.
- **Show and forbid, as two calls** (D4.3): show the model its own earlier answer and forbid that approach. Only the one-call version (name and avoid) was run.
- **Disagreement mining / debate** (D6.B8): build from where two earlier answers differ.
- **Plain originality cue** (D4.1): the log's own source (IDEAFix) found that a plain "think outside the box" beat structured methods. It was never run.
- **Step-back and analogical prompting** (D4.5, D4.6).
- **Outsider persona** (D6.B6). Evidence on accuracy is mixed, but personas spread answers apart.
- **Self-refinement dose** (D7.7): more rounds. Discarded on evidence from other tasks, but length is the main driver here.

Never on any list:
- **Population (evolutionary) arrangement:** show the model the best claims found so far by other calls and ask it to beat them. D1.2 rejected this as a test bench, never as a mechanism. It is the arrangement behind published new mathematical results.
- **Program as a filter:** the model writes many claims and the program keeps the best. Where a checker exists, this may be the most practical mechanism of all.
- **Effort combined with the leading text:** keep going with long shot at `--effort high`.
- **Cross-model arrangements:** for example Opus proposes, Sonnet refines.
- **Best of N plain samples,** cost-matched. Checked offline below.

## Offline check: best of N plain samples (no model calls)

From the 24 plain answers per cell, 400 random draws: how often does the best of 5 plain answers (about the cost of one Opus keep going with long shot answer) give an original claim against the other 19? Integers, Opus 0% and Sonnet 0%; tic-tac-toe, Opus 24% and Sonnet 0%. Keep going with long shot: Opus 67% to 100% per cell. Resampling does not explain the leader's effect.

## Proposed change to the method (needs the user's agreement)

- **The critic discards only on requirements and duplicates.** Familiarity becomes a tag, not a reason to discard.
- **Each round has two tracks:** a "known strong" track (techniques with published effects, chosen by expected impact) and an "unexpected" track (the method's least expected candidates), each with its own slots, so the originality push is kept without starving impact.
- **Every round keeps a length or cost control** where one can run.

**Adopted by the user on 7 December 2026.** From decision 9 on, the critic discards only for failed requirements or duplicates, and familiarity is a tag. Each round has a known-strong track and an unexpected track.

# Decision 9 and pilot 11 (7 December 2026): the screening batch

Under the adopted rule (familiarity is a tag), the screen takes eight strong options from the review, all untested: brainstorm then select (`brainstorm_select`), verbalised sampling (`verbalized`), the plain originality cue (`originality_cue`), principle or analogy first (`principle_first`), the population loop (`population`: the three right plain claims that equal the plain envelope on the most objects, shown with "beat all of them"), show and forbid as two calls (`show_forbid`: the model's own plain answer, sample s), disagreement mining (`disagree`: plain samples s and s+12), and keep going with long shot at `--effort high`. Texts are in `lab/prompts.py`, arrangements in `prior_prompt` in `lab/run.py`. The arrangements reuse the batch 1 and batch 10 plain calls, which are also the scoring pool. That is fair for an arrangement, but its true cost includes those calls.

**Pilot 11** (2 calls, $2.33): keep going with long shot at high effort, Opus. Both calls were original against the 24-plain pool, with widest originals of 1,650 integers and 48 positions, close to what the same text gives at default effort (2,888 and 42). But they cost $0.66 and $1.67 (32,000 and 83,000 tokens), near the maximum-effort plain prompt. So the high-effort arm runs on Sonnet only in the screen.

`python3 lab/run.py batch11 --dry-run`: 90 calls, 3 answers per cell for seven arms, plus the high-effort arm on Sonnet (3 per world).

# Batch 11 results: the screen (7 December 2026, 90 calls)

Agreed by the user at about $5, capped at $8. Cost $6.09, no errors. Raw replies: `results/batch11.jsonl`. Scored against the 24-plain pool (plain: Opus 1 of 48, Sonnet 0 of 48). A screen: 3 answers per arm per cell, so 6 per model.

| Arm | Opus original | Sonnet original | Wrong claims (Opus / Sonnet) | Mean cost (Opus / Sonnet) |
|---|---|---|---|---|
| Population loop (shown the 3 best plain claims, "beat all of them") | 6 of 6 | 6 of 6 | 1 of 18 / 1 of 18 | $0.25 / $0.05 |
| Disagreement mining (two earlier answers) | 4 of 6 | 2 of 6 | 2 of 18 / 3 of 18 | $0.12 / $0.02 |
| Show and forbid, two calls | 3 of 6 | 2 of 6 | 0 / 2 of 18 | $0.08 / $0.02 |
| Keep going with long shot, high effort (Sonnet only) | (pilot: 2 of 2) | 4 of 6 | — / 0 | ($1.16) / $0.16 |
| Brainstorm then select | 2 of 6 | 0 of 6 | 0 / 0 | $0.08 / $0.02 |
| Plain originality cue | 1 of 6 | 0 of 6 | 0 / 0 | $0.06 / $0.02 |
| Principle or analogy first | 0 of 6 | 0 of 6 | 0 / 0 | $0.05 / $0.02 |
| Verbalised sampling | 0 of 6 | 0 of 6 | 0 / 0 | $0.04 / $0.02 |

- **The population loop is the strongest screen result:** every answer on both models was original. It is the first arm to give originals in all of Sonnet's tic-tac-toe answers. Widest originals: Opus 1,238 integers and 50 positions (32 new against every earlier arm); Sonnet 86 integers and 139 positions. It is cheap on Sonnet ($0.05). Caveat: it is shown the best plain claims, which are also the pool it is scored against, so beating the pool somewhere is easier for it, as it was for the checker loop. Its widest originals are moderate, not large.
- **Show and forbid and disagreement mining** also work, more weakly. Disagreement mining costs correctness (5 wrong claims of 36).
- **High effort with the leading text on Sonnet:** 4 of 6, with the widest Sonnet original so far from a prompt mechanism (6,372 integers, 429 new against earlier arms). It costs 5 times as much as default effort ($0.16 against $0.03).
- **The famous one-call diversity prompts do nothing here:** brainstorm then select, the originality cue, principle or analogy first and verbalised sampling gave 0 to 2 of 6 on Opus and 0 of 6 on Sonnet.

What it shows: across eleven batches the same split holds. Mechanisms that give the model material to work on (its own earlier answers, other attempts' answers, a checker's report) or make it do several rounds of work produce originality. Instructions that only ask it to think differently, however well documented, do not. The critic's familiarity filter was not the reason those failed: the one-call diversity techniques fail here even when tested.

Limits: a screen with 3 answers per cell; the population loop and the arrangements reuse the scoring pool's calls (their true cost includes those calls); no correction for the number of arms.

# Batch 12 results: population loop confirmed and combined (7 December 2026, 48 calls, 46 usable)

Agreed by the user at about $9, capped at $13. **Cost $15.34, over the cap by $2.34.** The combined arm was a new kind of call and was not piloted; its Opus calls cost $0.68 to $1.96 each, and four ran at once when the cap was reached. The runner now counts calls still running against the cap (see "How to work"). Two Sonnet tic-tac-toe calls of the combined arm were refused by the safety filter mid-reply; not retried. Raw replies: `results/batch12.jsonl`. Scored against the 24-plain pool (plain: Opus 1 of 48, Sonnet 0 of 48).

| Arm (batch 12 only) | Opus original | Sonnet original | Wrong claims (Opus / Sonnet) | Mean cost (Opus / Sonnet) |
|---|---|---|---|---|
| Population loop (samples 3 to 8) | 12 of 12 | 9 of 12 | 1 of 36 / 6 of 36 | $0.27 / $0.05 |
| Population loop with keep going plus long shot | 12 of 12 | 10 of 10 | 1 of 36 / 0 of 30 | $0.90 / $0.08 |

- **The population loop is confirmed.** With batch 11: Opus 18 of 18, Sonnet 15 of 18 (both p < 0.001 against plain). It is the strongest mechanism on Sonnet so far (keep going with long shot: 9 of 24).
- **Its weak spot is Sonnet in tic-tac-toe:** 7 of 27 claims wrong over both batches. The model reaches for claims that beat what it is shown and overshoots.
- **The combination adds little width:** widest originals Opus 1,570 integers (against 1,238) and 50 positions (the same); Sonnet nothing wider. Objects new against every earlier arm: 97, 0, 46, 0. It costs 3.3 times as much on Opus. Its one gain is correctness on Sonnet: no wrong claims in tic-tac-toe (0 of 12, against 6 of 18 for the population loop alone in this batch).
- **Widths for comparison:** keep going with long shot reached 2,887 integers on Opus (14.4%), the population loop 1,570 at most. The population loop is original more often; keep going with long shot reaches further when it is.

What it shows: showing the model the best known answers and asking it to beat them makes it original almost every time on both models, cheaply. It does not by itself push far past the known answers. Rounds of work on top of it cost more and do not push further here.

**Proposed next (batch 13, needs the user's agreement), about 28 calls, about $5, capped at $7:**
- **Iterated population, round 2 (24 calls):** the same prompt, but the 3 claims shown are the best from plain plus all population answers of batches 11 and 12. Six answers per cell. Measure: originality against plain plus round 1 (does a second round push further, or stall?). This is the step from a one-shot loop to an evolutionary one, a strong known path (FunSearch, AlphaEvolve) tagged familiar, not discarded.
- **Pilot: population loop on the rule worlds (4 calls, one per cell):** cost and parse check before a transfer batch.

# Batch 13 and pilot 13 results: a second population round, and the loop on conditions (7 December 2026, 28 calls)

Agreed by the user at about $5, capped at $7. **Cost $7.34 (batch 13 $6.84 against its $5 cap, pilot 13 $0.50).** The new guard priced running calls at the dearest call so far; cheap calls set that price, then four Opus tic-tac-toe calls started together at $0.61 to $1.89 each. Its last two calls were not started (22 of 24 usable). The guard now prices each running call at no less than $1 (Opus) or $0.25 (Sonnet); unstarted calls run on the next start of the batch. Raw replies: `results/batch13.jsonl`, `results/pilot13.jsonl`.

## Batch 13: round 2 of the population loop

Shown the 3 best claims from plain plus every population answer of batches 11 and 12 (in three of four cells all three were round 1 claims). Scored against plain plus round 1. For comparison, each round 1 answer scored the same way against plain plus the other round 1 answers.

| Cell | Round 2 original against plain + round 1 | Round 1, same test | Objects beyond plain + round 1 | Wrong claims | Cost per call |
|---|---|---|---|---|---|
| Opus integers | 5 of 6 | 6 of 15 | 2,253 of 19,999 | 4 of 18 | $0.28 |
| Opus tic-tac-toe | 0 of 4 | 0 of 15 | 0 | 0 of 12 | $1.00 |
| Sonnet integers | 1 of 6 | 4 of 15 | 39 | 0 of 18 | $0.03 |
| Sonnet tic-tac-toe | 2 of 6 | 0 of 13 | 67 | 3 of 18 | $0.16 |

- **Pooled, round 2 beats more round 1 samples only weakly:** 8 of 22 against 10 of 58 (p = 0.07; Opus 5 of 10 against 6 of 30, p = 0.08).
- **Where it pushes, it pushes far:** in Opus integers round 2 more than doubled the objects beaten (round 1 had beaten plain on 2,232; round 2 beat plain plus round 1 on 2,253 more). Its widest claim, `d <= 2**(omega-1)*(bigomega-omega+2)*(n/rad/spf**(bigomega-omega))**0.85`, is tighter than everything before on 2,238 integers. The cost is correctness: 4 of 18 claims wrong.
- **Elsewhere it stalls:** Opus tic-tac-toe found nothing past round 1 at $1 a call; Sonnet integers almost nothing.

## Pilot 13: the population loop on conditions (rule worlds)

Shown the 3 best plain conditions of batch 7b. Original in all 4 cells (Opus 2 of 2, Sonnet 2 of 2), 1 wrong condition of 12, $0.13 a call on average. Widest: Sonnet 64 integers and 27 positions; Opus 10 integers and 33 positions. It carries over in this pilot, with moderate width.

What it shows: a second round is not a reliable gain. It helps where round 1 left room (Opus integers) and costs correctness there; where round 1 had already found the edge, more rounds find nothing. The population loop does carry over to conditions in the pilot.

**Proposed next (batch 14, needs the user's agreement), 48 calls, about $7, capped at $10:**
- **Held-out population loop (24 calls, bound worlds, 6 per cell):** shown the 3 best claims of the batch 1 plain answers only, and scored against the 12 batch 10 plain answers it never saw. This tests the loop's main caveat, that it is scored against the very claims it is shown.
- **Population loop on conditions (24 calls, rule worlds, 6 per cell):** the transfer test, against batch 7b's 12 plain answers per cell.

# Batch 14 results: held-out population loop, and the loop on conditions (7 December 2026, 48 calls, 47 usable)

Agreed by the user at about $7, capped at $10. Cost $6.88. The cost guard held back one call (Opus, tic-tac-toe conditions, sample 6), so 47 of 48 are usable. No refusals. Raw replies: `results/batch14.jsonl`.

## Held-out population loop (bound worlds)

Shown the 3 best claims of the 12 batch 1 plain answers only. Scored against the 12 batch 10 plain answers it never saw, and also against all 24.

| Cell | Original against the unseen 12 | Original against all 24 | Widest against all 24 | Wrong claims |
|---|---|---|---|---|
| Opus integers | 6 of 6 | 6 of 6 | 461 | 1 of 18 |
| Opus tic-tac-toe | 6 of 6 | 6 of 6 | 50 | 1 of 18 |
| Sonnet integers | 5 of 6 | 5 of 6 | 6,323 | 0 of 18 |
| Sonnet tic-tac-toe | 5 of 6 | 5 of 6 | 163 | 3 of 18 |

- **The main caveat does not explain the effect.** The held-out loop was original in 22 of 24 answers against plain answers it never saw. The fair baseline, batch 1's plain answers against the same unseen 12, scored 4 of 48 (p < 0.001). It also stayed original against all 24, including claims better than any it was shown.
- **Caution on width:** Sonnet's widest (6,323 integers) is a shown claim with `floor` added. Since `d` is a whole number this is right and tighter, but it is a small adjustment, which the prompt asks the model not to rely on. The Dalmatian test counts it. The other widest claims are new constructions.

## Population loop on conditions (rule worlds)

Shown the 3 best plain conditions of batch 7b, scored against the 12 batch 7b plain answers per cell (plain: 0 of 24 per model).

| Model | Original (batch 14) | With pilot 13 | Wrong conditions | Cost per call | Keep going with long shot, batch 7b |
|---|---|---|---|---|---|
| Opus | 9 of 11 | 11 of 13 | 4 of 33 | $0.20 | 6 of 12, none wrong |
| Sonnet | 9 of 12 | 11 of 14 | 1 of 36 | $0.04 | 4 of 12, 6 wrong |

- **The population loop transfers to conditions,** more often than keep going with long shot on both models, at lower cost. On Sonnet it is also more often right. Widths are moderate: Opus 11 integers and 33 positions; Sonnet 65 integers and 27 positions.

What it shows: the population loop is the most reliable mechanism found. Shown a few good existing answers and asked to beat them, both models give original answers in roughly 9 of 10 attempts, on both kinds of task, and not only against the answers they were shown. It does not make the answers reach far, and Sonnet sometimes takes the easy route of a small adjustment.

**Proposed next (batch 15, needs the user's agreement), 4-call pilot then 48 calls, about $8, capped at $11:** two one-call variants aimed at width, which is the loop's weak point.
- **Population loop, "as many objects as possible":** the last sentence becomes "Give answers that beat all of them on as many objects as possible; small adjustments such as rounding do not count." This tests whether naming width and banning the easy route makes it reach further.
- **Population loop plus licensed long shot (without keep going, which tripled the cost):** this tests whether the risk allowance buys width.
- 6 answers per cell on the bound worlds. The pilot is one Opus tic-tac-toe call per arm (the dearest cell), and the batch is quoted again if a pilot call costs over $0.80.

# Pilot 15 and batch 15 results: aiming the population loop at width (7 December 2026, 50 calls, 45 usable)

Agreed by the user at about $8, capped at $11. The pilot was 2 calls (one Opus tic-tac-toe call per arm; the proposal said 4 by mistake): $0.46 and $0.51, under the $0.80 re-quote line. The batch was capped at $10 so pilot plus batch stayed under $11. **Cost $9.78 ($0.97 pilot, $8.81 batch).** The guard held back the last 5 Opus tic-tac-toe calls of the long-shot arm. No refusals. Raw replies: `results/pilot15.jsonl`, `results/batch15.jsonl`.

Both arms show the same 3 claims as the population loop of batches 11 and 12 (best of the 24 plain answers), so they compare directly with it. "Widest" is the per-call largest number of objects on which one claim beats the plain pool.

| Cell | Arm | Original | Median widest | Largest | Wrong claims | Cost per call |
|---|---|---|---|---|---|---|
| Opus integers | population loop | 9 of 9 | 102 | 1,238 | 0 of 27 | $0.13 |
| | as many objects as possible | 6 of 6 | **1,234** | 1,570 | 0 of 18 | $0.18 |
| | with long shot | 6 of 6 | 102 | 1,238 | 0 of 18 | $0.14 |
| Opus tic-tac-toe | population loop | 9 of 9 | 42 | 50 | 2 of 27 | $0.40 |
| | as many objects as possible | 7 of 7 | 42 | 47 | 1 of 21 | $0.72 |
| | with long shot | 2 of 2 | 67 | 84 | 1 of 6 | $0.79 |
| Sonnet integers | population loop | 8 of 9 | 86 | 5,520 | 0 of 27 | $0.04 |
| | as many objects as possible | 5 of 6 | 86 | 2,734 | 0 of 18 | $0.05 |
| | with long shot | 4 of 6 | 95 | 6,325 | 4 of 18 | $0.03 |
| Sonnet tic-tac-toe | population loop | 7 of 9 | 118 | 163 | 7 of 27 | $0.06 |
| | as many objects as possible | 6 of 6 | 3 | 163 | 2 of 18 | $0.07 |
| | with long shot | 5 of 6 | 3 | 139 | 6 of 18 | $0.06 |

- **Naming width works for Opus on integers only:** the typical answer beat plain on 12 times as many integers (median 1,234 against 102), with no wrong claims, at little extra cost. In tic-tac-toe it changed nothing and cost 1.8 times as much.
- **On Sonnet, naming width did not widen anything.** In tic-tac-toe the typical answer got narrower, though less often wrong (2 of 18 against 7 of 27).
- **The long-shot allowance does not buy width.** It adds wrong claims on Sonnet (10 of 36). Sonnet's largest integer claim again comes from rounding the shown claims, which the Dalmatian test counts. Opus tic-tac-toe looks wider, but on 2 calls only.

What it shows: the population loop's reach is mostly set by the model and the task, not by the wording of its last sentence. The one clear gain is Opus on integers when asked for as many objects as possible. For reach, the evidence still points to more rounds of work on Opus (keep going with long shot, widest 2,887 integers) and to higher effort.

**Proposed next (needs the user's agreement), no model calls:** write the deliverable, a short catalogue of the prompt mechanisms found, as `mechanisms.md`. For each mechanism it gives:
- the exact text, or the arrangement of calls;
- when to use it;
- what it gave on each model, its cost and its error rate;
- what did not work.

The remaining questions are listed as optional later batches: the 5 held-back calls, the population loop at higher effort on Sonnet, and the loop with a checker's report.

# Decision 10 (7 December 2026): a task outside both worlds, and the risk level

Asked for by the user through the first session ("Sounds good to me" to its three next steps). That is agreement to the direction, not to any batch. Two proposals follow, each needing its own yes. Batches 14 and 15 ($16.66) moved it from 18% to 24%, so roughly $3 of API-price calls per 1% (including this session's own work).

## Part A: which task (the method as it now stands)

Requirements:
- Answers are checked by a program but are not formulas.
- Model output is never run as code; answers are data that we parse.
- Each answer covers several instances ("objects"), so the Dalmatian test carries over: an answer is original if it is right on all its instances and beats every plain answer on at least one.
- Answers can be wrong.
- There is room above what models recall.
- Nothing needs downloading.
- Outputs stay short.

Familiarity is a tag, not a reason to discard.

| # | Candidate | Answer | Measure per instance | Tags |
|---|---|---|---|---|
| 1 | Sets with no 3-term arithmetic progression in {1..N}, for several N | a list of integers | size | familiar (Salem-Spencer; cousin of the FunSearch cap sets). The usual answer is the base-3 construction, well below optimal |
| 2 | Worst-case inputs for routing heuristics: up to 10 points with integer coordinates, making nearest neighbour (and others) far from the optimal tour | points, plus a claimed ratio | the claimed ratio, true if the actual ratio reaches it | adjacent published work (LLM-built hard instances via program search, 2026) |
| 3 | Golomb rulers | marks | length | familiar; optimal rulers are widely tabulated |
| 4 | Binary codes of length n and distance d | codewords | number of codewords | familiar (coding theory); known optimal codes (Hamming) saturate some instances |
| 5 | Triangle-free graphs with small independence number (Ramsey lower bounds) | edge lists | number of vertices | familiar; long outputs |
| 6 | Scheduling instances given in the prompt | a schedule | makespan | familiar (operations research, OPRO) |
| 7 | Smallest-clue puzzles: 6×6 Sudoku-like grids with a unique solution | a grid | number of givens | less familiar; the checker needs a uniqueness solver |
| 8 | Word lists with a letter property, checked against the system dictionary | words | count | less familiar |

Critic's pass (discard only for failed requirements or duplicates):
- **3 fails "room above recall":** optimal rulers to length 27 and beyond are tabulated, so plain would reach the optimum.
- **8 fails "measures originality":** letter-level checks mostly measure tokenisation, and the system dictionary's notion of a word differs from the models'.
- **Kept:** 1, 2, 4, 5, 6, 7.

Tracks:
- **Known-strong: 1.** It is the closest to the bound worlds (a famous default answer, the base-3 construction; exact optima known to N = 211, so headroom can be reported) while changing the kind of answer from a formula to a construction.
- **Unexpected: 2.** The answer is an adversarial instance, a different kind of creative act (find where a method breaks). The claimed ratio makes correctness real: the model must compute what its instance does.

## Check outside the candidates' own literature (step 3)

- **Recall risk, task 1:** exact values of the largest such set are tabulated to N = 211 (OEIS A003002; Dybizbański 2012 computed n ≤ 123, with example optimal sets at the jumps). So models may recall sizes and a few sets. Choose N away from small tabulated examples (for example 40, 80, 120, 160, 200), and report the gap to the known optimum.
- **Task 2 is partly published:** LLM-human loops have built hard instances for bin packing, knapsack and k-median by searching over programs (arXiv 2601.16849, January 2026). Our version differs: one call, the instance written directly, no program search. It is still a fair test of transfer.
- **Neighbouring field, design fixation** (engineering design research): people shown example solutions tend to copy their features. Restrictive examples lower originality; expansive ones can raise it; telling people not to copy changes little. **Prediction for this batch:** on constructions the population loop may copy the shown sets (a small adjustment), as Sonnet already did with `floor`. This needs watching, and widths should be reported, not only the original rate.

Sources for step 3:
- Dybizbański, "Sequences containing no 3-term arithmetic progressions", Electronic Journal of Combinatorics 19(2), 2012: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v19i2p15
- Gasarch and Glenn, survey of exact values (arXiv 2501.01634): https://arxiv.org/abs/2501.01634
- 2026 note on r_3(N) to N = 211 (arXiv 2606.04016): https://arxiv.org/abs/2606.04016
- "The Art of Being Difficult" (arXiv 2601.16849): https://arxiv.org/abs/2601.16849
- Design fixation and examples (ICED11, Design Society): https://designsociety.org/download-publication/30477/the_impact_of_examples_on_creative_design_explaining_fixation_and_stimulation_effects

## Proposal A: pilot 16, then batch 16 (each needs the user's yes)

- **Pilot 16 (8 calls, about $2, capped at $4):** both tasks, plain and keep going with long shot, one call each per model. It checks parsing, cost per call, and whether plain already reaches the optimum (if it does, the task is dropped).
- **Batch 16, quoted again after the pilot:** per task, 12 plain answers per model, then 6 each per model of the population loop, keep going with long shot, and the checker's report followed by keep going (the report says whether each answer holds, and where it fails). That is 60 calls per task, run in two steps (plain first, since the population and checker arms build on plain answers).
  - **Likely cost from today's per-call prices:** about $8 per task (Opus about $7, Sonnet about $1), so about $16 for both tasks (120 calls) or $8 for one (60 calls).
- **Build needed first (no calls):** two new worlds, their parsers, checkers and checker reports, and tests.

## Proposal B: batch 17, the risk level in keep going with licensed long shot (needs the user's yes)

The first session's inference, not an established result: the 70% allowance is barely spent (2 wrong claims of 144 over 48 answers, where one answer a call at 70% would give about 14 wrong), while the "gamble" rewordings did raise wrong claims. So the level looks like an untested dial.
- **Arms:** the same text with "about 50% likely" and with "about 30% likely", 6 answers per model per bound world each: 48 calls. They are compared with the 48 existing answers at 70% (same task text and models).
- **Measures:** wrong claims (is the allowance spent?), original rate and reach.
- **Cost:** about $6.50 (Opus about $0.23 an answer, Sonnet $0.03), capped at $9. No pilot is needed: it is the same kind of call with one number changed.
- **Smaller alternative:** 50% only, 24 calls, about $3.20, capped at $5.

# Analyses of the records after review round 6 (17 December 2026, no experiment call)

**Why.** Round 6's reviewers said the Research rating would move most from analyses of records already held. The user was asked whether to write up or run these first, and answered "you can keep going". Read as: go on with the work that needs no further yes. That covers these analyses. It does not cover changing the frozen skill text or any batch of calls; a draft of the corrected text and a quote go to the user first.

**Status of the results.** All of this is after the fact: the definitions below were written before the programs were run, but after the batches were scored and after reviewers had looked. None of it is a planned test and none of it can confirm a claim. The planned figures in `research.md` stay as they are.

**Definitions, fixed before the programs were run.**
- **1. Answers that repeat a shown draft.** Arms: beat the drafts and level 4 (the batch), beat the drafts at effort `high` (follow-up A), both models. For each reply given and each case with a right answer: does its value equal the value of a right answer for that case in one of the three drafts that reply was shown. Split by whether the repeated value is the best known value for the case (repeating it is then correct) or below it. Also the count of replies that equal a draft on every case. **Beside it, for the same draft sets:** the same rate for the plain replies that were not among those drafts, and for plain at effort `high`. These never saw the drafts, so their rate is how often answers agree without copying.
- **2. What the original replies are.** Each reply that is original by the study's rule is sorted by the cases that make it original: it reaches the best known value on at least one of them, or it only improves on the plain replies and stays short of the best known. Then, per task, model and arm: how many different answers there are among the original replies (by case values, and by the constructions given).
- **3. Best of two plain replies at effort `high`.** Per task and model, over every pair of the 4 plain replies at effort `high` (a refused reply counts as not original and closes no gap): the share of pairs with at least one original reply, the mean of the larger gap closed, and the pair's output tokens. Set beside one reply of beat the drafts and of level 4 with their draft calls' tokens. Mean over tasks. Opus is the question; Sonnet is shown beside it.
- **4. Scoring against plain replies the arm did not see.** For beat the drafts, level 4 and beat the drafts at effort `high`: each reply scored again (original, gap closed, beats a plain reply) against only the 5 plain replies of its task and model that were not its drafts. For the same 5-reply sets: the plain reply at effort `high` with the same sample number, and the 5 plain replies themselves, each against the other 4. T2 and the follow-up's T3 are then run again on these figures as a check on how much the shared drafts matter, not as tests.
- **5. The retest's open requests** (`results/skilluse-fz4unnamed.jsonl`): fit to the request's stated limits and overlap with the plain replies, by the package's existing programs, and answers repeated across runs.
- **6. Opus on `permutations` across the skill's texts:** a table of original replies by text, model and level, from the installed-skill records.

**Code and output:** `lab/study3extra.py` and `results/study3-extra.txt` (1 to 4); `lab/skilluse_extra.py` and `results/skilluse-extra.txt` (5 and 6).

**Results, third study (1 to 4).** The program first gives the scorer's own figures again from the records: 199 figures, all equal. Every figure the round 6 reviewers gave for these four questions was reproduced.

- **1. Answers that repeat a shown draft.**
  - **Sonnet:** beat the drafts 31 of 84 cases (12 at the best known value, 19 below it); level 4, 36 of 84 (13 and 23); beat the drafts at effort `high`, 15 of 69, every one at the best known value.
  - **Opus:** beat the drafts 16 of 33 (12 and 4); level 4, 12 of 27 (9 and 3).
  - **Replies equal to one draft on all three cases:** Sonnet 5 of 28 at level 3 and 5 of 28 at level 4; Opus 1 of 11 and 0 of 9; none at effort `high`.
  - **Beside it:** plain replies that never saw those drafts match them more often (0.63 to 0.70 of cases), because plain replies are much alike. Plain replies at effort `high` match them in 0.25 to 0.36 of cases on Sonnet and 0.59 to 0.73 on Opus. So equal values are not proof of copying. What the count does show is that on Sonnet at normal effort a fifth of the drafts-arm replies are a draft given back, and 19 and 23 of the repeated cases are below the best known value.
  - **By task:** Sonnet's repeats sit in `worst` (11 and 10 of 12), `spread` (6 and 10 of 12) and `heilbronn` (7 of 12 at level 3). `queens` has 0 and 1.
- **2. What the original replies are.**
  - **Reaching the best known value, against only improving on plain:** Sonnet plain 2 and 5; effort `high` 11 and 12; beat the drafts 8 and 11; level 4, 6 and 14; beat the drafts at effort `high` 13 and 10. Opus plain 0 and 2; effort `high` 2 and 3; keep going 1 and 3; beat the drafts 3 and 6; level 4, 3 and 5. No reply went above a best known value.
  - **Many original replies are one answer.** On Sonnet's `addchain` all 14 original replies give the same three values, as 2 or 3 different chains in an arm. On `worst` all 4 replies at effort `high` give the same values, in 4 different orders. On Opus's `divchain`, in every arm but plain, a reply is original through one case and one value (N = 100 at 77).
- **3. The better of two plain replies at effort `high`.**
  - **Opus, 3 tasks:** an original reply in 13 of 18 pairs (0.72), mean gap closed 0.45, about 137,000 output tokens and $2.76 a pair. One level 3 reply with its drafts: 9 of 12 (0.75), 0.40, about 153,000 tokens, $3.11. One level 4 reply: 8 of 12 (0.67), 0.41, about 125,000 tokens, $2.55. So at equal tokens the levels are not shown to beat thinking longer on Opus. Before this the log could only say that the levels gave more than one effort `high` reply at about twice its tokens.
  - **Sonnet, 7 tasks:** 40 of 42 pairs (0.95), gap closed 0.59, $1.21 a pair, against 23 of 28 for one reply at effort `high` ($0.60) and for beat the drafts at effort `high` ($1.64).
- **4. Scored against the 5 plain replies the arm did not see.**
  - **Sonnet:** beat the drafts 20 of 28 (planned figure 19); level 4, 23 of 28 (20); beat the drafts at effort `high` 23 of 28 (23). Plain at effort `high`, same sample, 24 or 25 of 28 (23).
  - **Opus:** beat the drafts 9 of 12 (9); level 4, 8 of 12 (8). Plain at effort `high`, same sample, 8 of 12 against beat the drafts' sets and 5 of 12 against level 4's sets (5).
  - **The two tests as checks:** T2 gives a mean difference of 0.536, p = 0.031 (planned 0.554, p = 0.031). T3 gives -0.036, p = 1 (planned 0.000, p = 1). The arm's own drafts being in the plain pool did not make the planned results.
  - **A caution:** on Opus the effort `high` figure moves from 5 to 8 of 12 with the choice of pool. Five replies make a pool that is easier to beat than eight, and these five are not a random five.

**Results, the installed skill (5 and 6).** The program's table of 50 bound-task cells agrees with every published count checked against it. Two matching rules are given for open requests: rule b is the one the earlier summaries use, and rule c is looser.

- **5. Open requests** (3 requests, 2 models, 3 replies a cell, so 18 replies an arm). "Plain" here is the first installed batch's own no-skill replies for the same request and model.
  - **Share of items also in plain replies,** rule b and rule c: no skill 21% and 56%; the one line with no skill 14% and 21%; level 2 named 10% and 14%; no level named on the second text 4% and 7%, on the third 4% and 8%, on the fourth 0% and 1%.
  - **Replies that keep to the request's stated limits:** no skill 18 of 18; the one line 17 of 18; level 2 named 16 of 18; no level named 14, 15 and 16 of 18 on the second, third and fourth texts. Both misses on the fourth text are Sonnet gift replies with items of 9 words against a limit of 8.
  - **Items that come back in another reply of the same cell,** rule b and rule c: no skill 21% and 56%; fourth text 2% and 15%. By rule c every one of the six fourth-text cells has an answer in 2 or more of its 3 replies, and all 3 Opus gift replies hold a framed map of the first run.
  - **The reviewers' points:** 0% overlap in the six fourth-text cells holds by rule b. "Foxing" in 2 of 3 Opus name replies holds. "Reading Week" in 2 of 3 Sonnet name replies holds. Sonnet over the word limit in 2 of 3 gift replies holds. "Thirty sealed envelopes" is in 2 of 3 Opus gift replies, not 3; the third has "thirty sealed notes".
  - **One figure in the documents is against another pool.** The 56%, 25% and 10% given for no skill, the one line and level 2 are against the plain replies of the earlier open-request batches (sent directly, outside Claude Code, and a larger pool), by rule b. Against the installed batch's own no-skill replies the same rule gives 21%, 14% and 10%. The order is the same. The gap is smaller, in part because a no-skill reply is there compared with only two others.
  - **What it does not show:** there is still no arm with skills off and the same "give me more original ones" sentence, so the skill's share of the 0% cannot be told from the sentence's.
- **6. Opus on `permutations`, across the texts.** Original replies: second text 0 of 4 at level 2, 1 of 4 at level 3, 2 of 4 at level 4; third text 4 of 4 at level 4; fourth text 3 of 4 at level 3 and 3 of 4 at level 4. With no level named: 2 of 3, 0 of 3 and 2 of 3. No skill 0 of 4, and `xhigh` 3 of 4, both on the second text.
  - **The reviewer's "3 of 24" is both models at levels 2 to 4 on the second text.** Opus at levels 3 and 4 alone went from 3 of 8 to 6 of 8, and the rise is already there on the third text.
  - **What the records show to be the same in those cells:** the cost cap ($5), the model and the CLI version, three draft writers given the request word for word in every call, one or two further subagents asked for a program, and cost ($1.3 to $1.9 median). What differs is the text. The share of permutations beaten is small everywhere (0.3% to 3.7%).
  - **So the rise is not explained.** Four calls a cell cannot tell a change in the text from chance (3 of 8 against 6 of 8), and the records do not keep what the draft writers sent back.

**Three faults found in the existing programs, none changing a published count:** the item parser cuts an item at a colon or a dash before counting its words, which hid one 9-word item in a reply that already failed; it strips a closing quote; and a checking subagent is told from a draft writer only by the words "python" or "script" in its prompt.

**What these change in what the project says.** One thing: on Opus, levels 3 and 4 are not shown to beat thinking longer once tokens are equal (analysis 3). It is an after-the-fact reading on 3 tasks and 18 pairs that share replies. The rest leaves the planned results as they were and adds description: what an "original" reply is, and how often a draft is given back.

**Choices made in the program** and not fixed in the definitions above: a point value counts as reaching the best known within 0.000001, because coordinates carry six decimals; two constructions are the same if they differ only in what the checker ignores (order in a set, which colour is which in `queens`, the direction of a path); refused replies are left out of analysis 1 and counted as not original in analyses 3 and 4.

# Review round 6 (17 December 2026, no experiment call)

**Why.** the user's standing instruction is to stop at each achievement and take the package to the reviewers for the two scores. The achievement here: the third study's two follow-up runs, and the fourth frozen skill text with its retest as installed.

**What was done.**
- **Five reviewers** in the same roles as round 5 (evaluations scientist, post-training and alignment researcher, cognitive scientist, statistician, applied engineer), each a separate Opus subagent, given a copy of the package without `reviews.md`, told to make no model call and change no file. Each re-ran the scorers and recomputed figures from the raw records.
- **Record:** `reviews.md`, "Round 6", drafted by a Sonnet subagent from the five reviews and checked against them.

**Result.**
- **Research 6.5, Skill 5.5** (round 5: 6.4 and 5.0). All five gave the same two ratings.
- **Every headline count, token, cost, refusal and bar figure they recomputed held.** What they found wrong was wording around the figures, and result lines in the skill's own text.
- **Skill rose** because the shipped text is now a text that was run as installed, against bars written before the calls, with four of five met.
- **Skill stayed low** because: with no level named Sonnet starts no draft writer (0 of 5); no level is shown to beat raised effort on Sonnet (follow-up A, 23 of 28 against 23 of 28); four of the seven changes were not run; the retest had no control at the same time and no shell; bar 3 changed the text and the cost cap together (8 of 8 against 4 of 8, Fisher's exact p about 0.08); and the frozen text states results the retest has changed (lines 47, 53, 133, 222).
- **Research barely moved** because the follow-ups added one "not shown to add" and one stopped run. Held down by: "original" mostly means reaching a known best, often one answer repeated; in Part 4 the drafts are 3 of the 8 plain replies the arm is scored against; the Opus comparison against thinking longer is open (B refused twice).
- **All five:** write the research up as it is; further research experiments are not worth their cost; the skill is not ready for public release.

**Corrected after the round (no model call).** The document errors the reviewers found, listed in `reviews.md`: the count of stale lines in the frozen text (more than one sentence), four untested changes and not three, six changes agreed by "sounds good" and the seventh by "Sure", two medians for one cell given their denominators, Sonnet's refusals added to the README's limits, the reused label T3, the page's task list, and the readings of bars 3, 4 and 5 in `research.md`. The earlier frozen texts are now copied into the package so each freeze can be read against the one before.

**Not done, and why.** The frozen skill text was not touched: any edit gives a new text that has not been run, and it needs the user's word. The no-call analyses the reviewers proposed were not run in this round. No new run was quoted.

**Put to the user (not answered at the time of writing).**
- **Research:** write up as it stands, or run the no-call analyses first (reviewers: about +0.5).
- **Skill:** leave it with its limits stated, or correct the text, freeze again and run one small retest with a shell and a control at the same time (reviewers: +0.5 to +1.5; 15 to 30 calls, $15 to $45 by their estimate, to be quoted before any call).

# The fourth freeze and its retest (17 December 2026, 54 calls, $37.38)

**Why.** Review round 5 put the skill at 5.0 and all five reviewers said the same thing: its text had fallen behind the third study, and the text as shipped had never been run. Their step (d) was to rewrite it, freeze it and run the 54-call retest again as installed. The user agreed to the changes ("sounds good", 17 December) and to the quote ("Sure").

**What was done.**
- **Seven changes to the instructions,** listed in `skillfrozen-plan.md`: level 3 as the default for a better answer; level 2 on a scored task only when drafts cannot be had; the checker loop added to the level's work; effort advice from the third study; a level or raised effort, not both (from follow-up A); a declined level 4 call falls back to level 3; best of several no longer listed as useless where a program scores.
- **Frozen and installed** before any call, with the plan section and its five bars written first. SHA-256 `97ae602f2a876d5c0428c8e1cd632c75a1fb93607886c0f70b213c71e5e6b0f9`.
- **Run:** two runners side by side, one per model, 09:07 to about 11:25. Sonnet had no cost cap on a call; Opus kept its caps.

**Result.** Four of five bars met. The table is in the plan.
- **Bar 1, met:** with no level named the skill was called in 5 of 6 and 9 of 9 calls on Sonnet, 6 of 6 and 9 of 9 on Opus.
- **Bar 2, not met:** a draft writer was started in 5 of 11 bound-task calls where the skill ran. Opus 5 of 6, Sonnet 0 of 5. On the two earlier texts this was 0 of 10 and 0 of 9, so the change worked on Opus and not on Sonnet. Four of the five Sonnet replies say they skipped the drafts.
- **Bar 3, met:** Sonnet at level 3 started three or more draft writers in 8 of 8 calls (third text: 1 of 8 with the cap, 4 of 8 without).
- **Bar 4, met:** Opus at level 4 original in 7 of 8 (two earlier texts: 14 of 16).
- **Bar 5, met:** Opus at level 3 original in 6 of 8 (second text: 5 of 8).
- **No bar:** Sonnet at level 3 original in 4 of 8, all on `graphs`. Fetching drafts is not shown to make Sonnet's replies original. With no level named the closing line got rarer (1 of 5 and 2 of 6 bound-task replies, against 4 of 4 and 5 of 5).

**Cost against the quote.** Quoted $30 to $45, cap $50; spent $37.38. With no level named, an Opus call on a bound task now costs a median $1.49 against $0.83, because it fetches the drafts.

**Decisions taken.**
- **The frozen text was not touched after the run.** Its sentence "In this form the text has not been run" is out of date. Correcting it would give a new hash and a text that has not been run, which is the gap round 5 named.
- **No further change for bar 2 without the user.** The supported advice for Sonnet is to name the level.

**Limits.** Three or four calls a cell; bars set by the author of the changes; Sonnet's cells changed text and cap together; four of the seven changes are not tested by this retest: the effort advice, the one-or-the-other rule, the declined level 4 instruction, and the note that picking the best of several plain answers is no longer listed as useless.


# Follow-up runs after review round 5 (16 and 17 December 2026, 32 calls made, $46.10 recorded)

The user answered the round 5 options with "let's try do it all". The two smallest runs the reviewers named were planned before their calls (`study3-plan.md`, "Follow-up runs after review round 5") and run with `lab/study3follow.py`. Both are additions made after the third study was scored and are labelled so. Records: `results/study3-follow.jsonl`. Score: `results/study3-follow-score.txt`.

- **A, beat the drafts at effort `high` on Sonnet (28 calls): not shown to add to effort `high`.** Original replies in 23 of 28 calls, against 23 of 28 for a plain request at effort `high`. The planned test (T3): mean difference per task 0.00, p = 1.00, interval −0.38 to 0.25. This is the reading fixed before the calls for an interval that includes zero.
  - **Gap closed:** 0.61 against 0.50 (difference 0.11, p = 0.44). Described only.
  - **Refusals:** 5 of 28 calls were refused by the safety check after 280,000 to 476,000 output tokens (`heilbronn` 3, `queens` 1, `snake` 1). Plain at effort `high` had none. Every reply that was given was original, so all 5 misses are refusals.
  - **Cost:** $1.64 a call with drafts against $0.60, for 2.7 times the tokens.
  - **Against beat the drafts at default effort:** original +0.14 (p = 0.63), gap closed +0.26 (p = 0.25). Against keeping the best of 7 plain replies: 0.69 against one half (p = 0.13).
- **B, a plain request at effort `xhigh` on Opus (12 calls planned): stopped after 2, both refused.** The safety check refused them after 143,000 and 166,000 output tokens ($6.28). So a plain Opus arm near the mechanisms' tokens cannot be had this way, and the Opus comparison against thinking longer stays open. It also shows that Opus is refused on long replies with no mechanism in the prompt.
- **What this means for the skill.** On Sonnet, a level and raised effort together gave no more original replies than raised effort alone, cost 2.7 times as much and were refused in 5 of 28 calls. The draft text now says to use one or the other.
- **Cost against the quote.** A was quoted at $20 to $30 and recorded $39.82, with perhaps $10 to $15 more not recorded (two calls that timed out, and up to three cut off when the session ended the first run). Each rise in the cap was the user's word ("go ahead and finish", then "sounds good" to $48). The lesson for the next quote: a mechanism at raised effort was an unmeasured kind of call, and its long replies cost up to eight times the mean.
- **Third study with its follow-ups:** 347 calls made, $217.91 recorded.
- **The skill draft** (`skill/creativity-booster-workspace/draft-4/SKILL.md`) has its open sentences filled from A. the user's "sounds good" on 17 December is read as yes to its six instruction changes (a seventh was added from follow-up A's result and agreed with the retest quote). It is not yet copied into `skill/creativity-booster/`: that waits for the user's answer on the retest quote.

# Review round 5 (16 December 2026, no experiment call)

**Why now.** the user, 16 December: "We need to check-in at different achievements to the reviewers and see where our score's at on the research and skill." The third study was the achievement.

**How.** Five Claude subagents in the same roles as before, each given the rebuilt package without `reviews.md`. Each re-ran the scorers and recomputed figures from the raw records. They made no model calls and changed no file. A sixth, cheaper subagent drafted the record of the round from the five reports; the author checked it and corrected three figures.

| Reviewer | Research | Skill |
|---|---|---|
| Evaluations scientist | 6.5 | 5 |
| Post-training and alignment researcher | 6 | 5 |
| Cognitive scientist | 6.5 | 5 |
| Statistician | 6.5 | 5 |
| Applied engineer | 6.5 | 5 |
| **Mean (round 4)** | **6.4 (6.4)** | **5.0 (5.4)** |

**What held.** Every count of original replies, every token and cost figure, the refusals and T2's p-value, as recomputed by all five.

**What did not hold, checked by the author against the records and corrected** (`research.md`, `mechanisms.md`, `all-mechanisms.md`, `skill/combined-draft/sources.md`, `README.md`, `study3-plan.md`, and the entries above and below):

- **The sampling control.** The scorer prints the chance that an arm's reply beats the best of k plain replies. One half means "as good as sampling". The documents had compared it with a plain reply's own figure. Against one half: Sonnet effort `high` +0.25 (p = 0.016), beat the drafts +0.18 (p = 0.078), level 4 +0.17 (p = 0.016); Opus beat the drafts +0.18, effort `high` +0.08, level 4 +0.03, keep going -0.18. k is capped at 7 while the tokens ratios run higher.
- **T2's interval.** 0.19 to 0.88 by inverting the exact test, not 0.30 to 0.79.
- **The rule for "original" in the third study.** The plan and `lab/study3.py` ask for one case with a right answer strictly better than every plain reply's. The documents said "right on every case and…". One reply differs: `s3-snake-sonnet-plain-4` (13, 24, wrong). With the stricter rule plain on Sonnet is 6 of 56. No other count changes, and T2 is computed by the plan's rule.
- **Tokens on Sonnet match on average, not per task.** Effort `high` against beat the drafts with drafts, thousands of output tokens: `spread` 78 against 35, `heilbronn` 78 against 32, `addchain` 51 against 73, `queens` 77 against 84, `snake` 39 against 76, `divchain` 69 against 76, `worst` 28 against 29.
- **Refusals.** All 8 Opus refusals are labelled "reasoning_extraction". 14 batch calls logged one stop and still replied (Sonnet 5; Opus 7 on the three reported tasks and 2 on `snake`), which answers the open note on `safety_stops` in the pilot entry below. Over the batch and the pricing step no call under 20,000 output tokens logged a stop (0 of 110) and every call over 150,000 did (8 of 8).
- **Wording.** "Buy nothing over raising the effort" is now "not shown to buy anything" (interval -0.63 to +0.50; no mechanism was run at effort `high`). "More than twice the price" on Opus holds for beat the drafts (2.25 times), not level 4 (1.85). "Carries over on both models" now says confirmed on Sonnet though not in every family, and descriptive on Opus.
- **The package** now carries the scorer's output files (`results/study3-score-*.txt` and `.json`), which were cited and missing.

**Not checked by the author, recorded as reviewers' findings:** the cognitive scientist's count of case answers copied word for word from a shown draft (30 of 84 for each of beat the drafts and level 4 on Sonnet; 11 of 33 and 12 of 27 on Opus).

**Not changed: the skill's text,** which is frozen. Against the third study: "Effort "high" alone gained little" (`SKILL.md`, line 104); level 4 as the default for a better answer; level 2 as what runs when no level is named; no word on refusals on Opus or on the third study. Changing it is the user's decision, and a changed text would need a rerun as installed.

**What the reviewers said would move the scores.** In "Where things stand", "Next". No run is agreed or proposed.

# Third study, part (c): the mechanisms on Opus, three tasks, descriptive (16 December 2026, 72 calls, $83.97)

**What was agreed and what was run.** the user agreed part (c) on a quote of 96 calls, $67 to $88, cap $95 ("we're at 61% weekly quota, so should be fine to run both"). The quote failed: 68 calls cost $79.37, and the runner stopped itself under the cap. The user then read plan usage at 66% and chose to finish `divchain` and stop ("you can follow the recommendation"). `divchain` stopped once on three refusals in a row; the stop went to the user, who agreed the last 7 calls ("sounds good"). So Opus is reported on 3 of its 4 tasks: `spread`, `heilbronn` (family E, points in a square) and `divchain` (family F, longest paths). `snake`'s 8 plain replies and 4 replies at effort `high` ($12.56) are in the records and out of every figure here (`--drop snake`). Dropping `snake` is a departure from the plan. It was decided on costs, times and refusals, before any Opus answer was scored. The 14 optional Sonnet calls at effort `xhigh` were not run.

Records: `results/study3-batch.jsonl`; scores: `results/study3-score-opus.txt` and `.json`, from `python3 -B lab/study3report.py score --model opus --drop snake`.

**Every figure below is descriptive.** The plan made no test for Opus. With 3 tasks the smallest p the sign-flip test can give is 0.25, so no p-value here can show anything, and none is quoted as evidence.

**Original replies** (on at least one case, a right answer better than every plain reply's; a refused call counts as not original and as wrong. First written here as "right on every case and…", which is the earlier studies' rule and not this plan's; corrected 16 December, review round 5. No Opus count differs between the two rules):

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

- **Beat the drafts gave the most original replies, 3 of 4 on each task,** and level 4 nearly as many. Both were ahead of effort `high` on `spread` and `divchain`; on `heilbronn` beat the drafts was ahead by one reply and level 4 level.
- **The control for more thinking does not settle it on Opus.** Beat the drafts minus effort `high`: original +0.33, gap closed +0.14. But beat the drafts used about 2.2 times the output tokens of effort `high` once its drafts are counted, and level 4 about 1.8 times. Effort `high` was the only raised effort run on Opus, so there is no plain arm at matched tokens. What can be said: at these settings the two mechanisms gave more original replies than effort `high`, for more than twice the price.
- **The control for more sampling.** Against the best of k plain replies (k from the tokens ratio, 2 to 7), beat the drafts was ahead of a plain reply by 0.42, effort `high` by 0.30, level 4 by 0.26, and keep going by 0.01 (below a plain reply on `divchain`, where 3 of its 4 calls were refused). [Corrected 16 December, review round 5: these compare the arm with a plain reply's own figure. The figure itself is the chance of beating the best of k plain replies, where one half means "as good as sampling": beat the drafts 0.68, effort `high` 0.58, level 4 0.53, keep going 0.32. Only beat the drafts is clearly ahead of sampling; keep going is behind it on all three tasks.]
- **Refusals.** 8 of the 36 calls of the three mechanisms were refused by the safety check after 4 to 34 minutes, and none of the 36 plain and effort `high` calls: keep going 4 (`heilbronn` 1, `divchain` 3), beat the drafts 1 (`heilbronn`), level 4 3 (`heilbronn` 2, `divchain` 1). None on `spread`. They cost $18.82 and were not run again. No call failed otherwise, and no answer that was given was wrong.
- **Keep going alone (level 2) was the weakest arm:** 4 of 12, a third of its calls refused, and no better than plain samples. On these tasks its long single reply is what the safety check stops.
- **How thin "original" is on `divchain`.** Opus's plain replies already reach the best known on two of its three cases (N = 30 and N = 50). Every original reply there is the same one step: 77 against 76 on N = 100, which is the best known.

**A wrong reference value, found by the scores and corrected.** The first scoring gave beat the drafts a gap closed of 6.28 on `spread`, which cannot be: the measure is at most 1 when the reference is the best possible. One reply (`s3-spread-opus-beat-2`) had a checked value of 0.366070 for n = 13, above the 0.366025, (√3 − 1) / 2, that `lab/families.py` gave as "proved best". The value was wrong. The file's source line named Wikipedia's table, which prints only "0.366…" for n = 13 and gives no closed form; the closed form was never checked against a source. Specht's table (packomania.com/csq/csq.html, read 16 December 2026) gives 0.366096007696 for n = 13, and agrees with the file for n = 7 and n = 10. The file now has that value and its source.

- **What changed.** Only "gap closed" on `spread`. Opus, beat the drafts: 6.279 to 0.208 on `spread`, 2.424 to 0.400 over all tasks. Sonnet: third-decimal changes (effort `high` 0.505 to 0.504 over all tasks). The table above is from the corrected scores.
- **What did not change.** Counts of original replies, "beats a plain reply", the sampling control and T2 do not use reference values. The pilot's decision to keep `spread` rested on plain replies leaving room below the best known, and a higher best known leaves more room.
- **Check of the other references.** Every checked value in the pilot, the pricing step and the batch (912 values) was compared with its task's reference: none is better. That shows no other reference is too low for the answers given. It does not show the references are the true bests; `heilbronn`'s n = 7 and n = 9 are still as recalled from a paper and not looked up, as its source line says.

**Checked by hand.** The per-reply values of all three tasks were printed from the checkers and the original counts recomputed; they match the report.

**What it says.**
- **On Opus the mechanisms that show drafts (levels 3 and 4) gave original replies on new kinds of task in 17 of 24 calls, against 2 of 24 for plain.** This is in line with the second study and the frozen skill's level 4 result, on tasks neither had.
- **It costs.** $2.55 to $3.11 a reply against $1.38 at effort `high`, and 4 of 24 calls refused.
- **Together with part (b):** beat the drafts carries over to new tasks on both models. Whether it beats simply thinking longer is answered "no" on Sonnet at equal tokens, and is not answered on Opus, where it had more tokens.
- **Limits.** 3 tasks in 2 families, 4 replies a cell, one day, the fourth task dropped on cost. "Original" is against Opus's own plain replies. Nothing here is a test.

**Cost of the third study:** pilot 69 calls, $16.75; pricing 22 calls, $18.93; batch 224 calls, $136.13 (Sonnet 140, $39.60; Opus 84, $96.53). In all 315 calls, $171.81.

**Next.** Review round 5, as the user asked: five simulated reviewers rate the research and the skill before any further run is proposed.

# Third study, part (b): the mechanisms on Sonnet, seven tasks (15 December 2026, 140 calls, $39.60)

Agreed by the user ("sure") on the quote of 140 calls, $28 to $46, cap $50. Run in two parts, 100 calls ($23.39) and 40 ($16.21), with a cost report between that judged no answer. Every call replied on its first run: no refusal, no failure, no stop on the subscription's limit. Records: `results/study3-batch.jsonl`; scores: `results/study3-score-sonnet.txt` and `.json`, from `python3 -B lab/study3report.py score --model sonnet`.

**Original replies** (right on every case and better than every plain reply of the task on at least one case; a plain reply is compared with the other 7):

| Task (family) | Plain | Effort `high` | Beat the drafts | Level 4 |
|---|---|---|---|---|
| `queens` (B) | 1 of 8 | 2 of 4 | 4 of 4 | 4 of 4 |
| `addchain` (C) | 0 of 8 | 4 of 4 | 4 of 4 | 2 of 4 |
| `worst` (D) | 0 of 8 | 4 of 4 | 0 of 4 | 2 of 4 |
| `spread` (E) | 1 of 8 | 4 of 4 | 3 of 4 | 2 of 4 |
| `heilbronn` (E) | 2 of 8 | 4 of 4 | 2 of 4 | 3 of 4 |
| `snake` (F) | 2 of 8 | 2 of 4 | 4 of 4 | 3 of 4 |
| `divchain` (F) | 1 of 8 | 3 of 4 | 2 of 4 | 4 of 4 |
| **All** | **7 of 56** | **23 of 28** | **19 of 28** | **20 of 28** |
| Gap closed, mean over tasks | 0.03 | 0.50 | 0.36 | 0.35 |
| Beats a plain reply, mean | 0.50 | 0.90 | 0.84 | 0.82 |
| Output tokens a reply, with drafts | 6,900 | 59,900 | 57,800 | 48,000 |
| Cost a reply, with drafts | $0.07 | $0.60 | $0.60 | $0.50 |

- **T2 is confirmed.** Beat the drafts against plain, share of original replies, task as the unit: mean difference 0.55 over 7 tasks, exact two-sided sign-flip p = 0.031, 95% interval from resampling tasks 0.30 to 0.79. The plan's bar was p below 0.05 with a positive difference. [Added 16 December, review round 5: the resampling interval is too narrow with 7 tasks; inverting the exact test gives 0.19 to 0.88. With one task at zero, 0.031 is the smallest p the test could give.]
- **It did not hold on every family.** On `worst` the four beat-the-drafts replies were short (4,300 output tokens against 27,800 at effort `high`) and three of them repeated a draft's values. Families B, C, E and F were positive.
- **The control for more thinking.** A plain request at effort `high` gave more original replies and closed more of the gap than either mechanism, at the same output tokens once the drafts are counted. Beat the drafts minus effort `high`: original -0.14 (p = 0.63), gap closed -0.15 (p = 0.50). Level 4 minus effort `high`: -0.11 (p = 0.66) and -0.15 (p = 0.30). Seven tasks cannot tell these apart, so the reading is "no better than effort `high`", not "worse".
- **The control for more sampling.** With k set per task from the arm's tokens over plain's (3 to 7), each arm's reply beat the best of k plain replies more often than a plain reply beat the best of k of the others: effort `high` by 0.48, beat the drafts by 0.43, level 4 by 0.42, each p = 0.016, the smallest the test can give. More plain samples do not explain any of the three. [Corrected 16 December, review round 5: against one half, which is "as good as keeping the best of k plain replies", the arms are ahead by 0.25 (effort `high`, p = 0.016), 0.18 (beat the drafts, p = 0.078, below one half on `worst`) and 0.17 (level 4, p = 0.016).]
- **Wrong answers.** None in the 84 replies of the three arms. Plain: 1 case of 168 (`snake`).
- **Uncorrected, descriptive comparisons** (all but T2): effort `high` and level 4 against plain on original, gap closed and beats a plain reply, each p = 0.016.

**Checked by hand.** The per-reply values of `worst`, `queens` and `addchain` were printed from the checkers and the original counts recomputed; they match the report.

**What it says.**
- **Beat the drafts carries over to new kinds of task on Sonnet,** which the second study and the confirming batch left weak (17 of 40 there).
- **Raising the effort is the simpler way to the same result on Sonnet.** This agrees with the frozen skill's runs. Effort is this project's yardstick and not its deliverable, so the finding for the skill is that on Sonnet its levels 3 and 4 buy nothing over effort `high` on tasks like these.
- **Limits.** 4 replies a cell, 7 tasks, one model, one day. "Original" is against Sonnet's own plain replies.

**Not run:** the 14 optional calls at effort `xhigh`. Part (c), Opus, is quoted (96 calls, about $67 to $88, cap $95) and waits for the user.

**Corrected on 16 December 2026:** the reference value for `spread`, n = 13, was wrong (see "Third study, part (c)"). Re-scored, gap closed at effort `high` went from 0.505 to 0.504 over all tasks (shown above as 0.50, first written as 0.51) and from 0.739 to 0.737 on `spread`; beat the drafts on `spread` from 0.288 to 0.287. Nothing else in this entry changed: the counts of original replies, "beats a plain reply" and T2 do not use the reference value.

# Third study: the pilot finished and the amended pricing step run (15 December 2026)

Agreed by the user ("Sounds good, you can proceed") on the quote of 24 calls, $12 to $20, cap $24. Run: 24 calls, **$19.64**.

**The pilot's last two calls.** `s3p-divchain-opus-plain-1` and `-2`, $0.71, both replied. By the unchanged rule `divchain` is kept on Opus, so Opus has 4 tasks (`spread`, `heilbronn`, `snake`, `divchain`), still in two families, and part (c) is 96 calls. The pilot stands at 69 calls, $16.75. Its replies were scored for the rule only, as in step 1.

**The pricing step.** 22 calls, $18.93: Sonnet 10 calls, $5.92 (`divchain`, `snake`, `spread`); Opus 12 calls, $13.01 (`divchain`, `snake`, `spread`). Records: `results/study3-price.jsonl`; logs beside it. No answer was scored.

| Arm | Sonnet: cost per call on the three tasks | Opus: cost per call on the three tasks |
|---|---|---|
| Plain at effort `high` | $0.44, $0.60, $0.46 | $0.85, $0.71, $1.18 |
| Keep going | not run on Sonnet | $0.61, $1.27, $0.51 |
| Beat the drafts | $0.34, $0.77, $0.08 | $0.99, $1.50, $0.34 |
| Level 4 | $1.07, $0.18, $0.11 | $1.00 (refused), $2.99, $1.05 |
| Plain at effort `xhigh` | $1.86 (refused), on `divchain` only | not run |

(Order in each cell: `divchain`, `snake`, `spread`.)

- **Two refusals in 22 calls, both on `divchain`.** The safety check stopped the Sonnet `xhigh` call after 22 minutes and 183,000 output tokens, and the Opus level 4 call after 8 minutes. By the plan neither is run again. In the batch such calls count as wrong and are reported per arm.
- **`safety_stops` in a reply counts these stops.** The two refused calls have 2. The three pilot calls that have 1 completed with a reply, so one stop does not always end a call.
- **Costs vary a lot within an arm.** Against the mean plain pilot call on the same task, effort `high` cost 1.4 to 6.4 times as much, keep going 1.8 to 2.5, beat the drafts 1.1 to 5.1, level 4 1.2 to 6.0. One call per cell cannot say which arms are dear on which tasks.
- **Time.** The longest call took 1,330 seconds (Opus level 4 on `snake`), inside the 3,600 allowed.

**Quote for the batch, from these costs** (the mean ratio per arm applied to every task's plain cost, and the highest ratio as the upper figure):
- **Part (b), Sonnet, 140 calls:** about $28 to $46, cap $50. In two parts, 100 calls and then 40, with a report between. About 3 hours of running at three calls at a time.
- **Optional, Sonnet at `xhigh`, 14 calls:** about $9 to $15, agreed separately after the 140. The one such call so far was refused.
- **Part (c), Opus, 96 calls:** about $67 to $88, cap $95, agreed separately after part (b).

Not agreed yet. Each needs its own yes.

# Third study: The user chooses options (b) and (c); the plan is amended and the code prepared (15 December 2026)

No model call was made. the user's message: "Let's move to B and C. As long as we don't need manual review. The reason why we came up with the tests we did in both researches were that we could systematically check the answers and measure it. Any test that is open to infinite possibilities makes it hard to evaluate creativity/originally against quality, since quality is subjective to the user requesting it."

**What was decided.**
- **(b)** a Sonnet study on the 7 tasks where Sonnet's plain pilot replies leave room, and **(c)** a described batch on Opus's kept tasks. Options (a) and (d) were not chosen.
- **No manual review.** Every count comes from the checkers in `lab/families.py`. No model's or person's opinion of an answer is used.

**What was written before any call** (`study3-plan.md`, "Amendment of 15 December 2026"):
- **The keep rule is unchanged;** it is read per model instead of on both at once. Sonnet alone: 7 tasks in five families. Both models: 3 tasks in two families, or 4 if `divchain` passes on its last two Opus pilot calls.
- **Sizes:** (b) 140 calls, plus 14 optional at effort `xhigh`; (c) 72 or 96 calls.
- **One planned test,** T2: beat the drafts against plain on Sonnet, sign-flip over 7 tasks. Its smallest possible p is 2 in 128. The plan's simulation puts the chance of reaching 0.05 between about a quarter (6 tasks) and three quarters (8 tasks). T1 and T3 (Opus) are withdrawn: 3 or 4 tasks cannot reach 0.05.
- **Opus `xhigh` is dropped** from pricing and from the optional part. This is the one place calls were removed, and it is the user's to reverse.
- **Pricing step amended:** each model's own three dearest tasks, one call per arm other than plain, and one Sonnet call at `xhigh`: 22 calls, after the 2 Opus pilot calls on `divchain`.
- **Run rules made exact:** plain replies first; a failed call is run once more and a refused one never; a call stopped by the subscription's limit is not a run; three failed calls in a row stop the runner; 3,600 seconds a call; k of the sampling control per task and model; no answer scored until a model's part is complete.

**What was changed in the code.**
- `lab/study3.py`: `tasks_by_model`, the amended `spec_price`, `spec_batch` with tasks per model, `run_batch` (parts by `--limit`, `--workers`, `--optional`), `refused`, `limit_hit`, `open_calls`, a `tasks` command. `python3 -B lab/study3.py test` passes. The runner was also run end to end against a fake model call and a temporary file (all 226 calls, a refusal, a timeout, a cost cap and a limit stop), with nothing written to `results/`.
- `lab/study3report.py` (written by an Opus subagent to a fixed specification, then checked): `status`, `score`, `test`.

**What is not known yet.** The cost of every arm other than plain on these tasks, which is what the pricing step is for. Three pilot calls carry `safety_stops: 1` in their reply although they completed; what that field means was not looked into. [16 December: looked into in "Review round 5", above.]

**Quote for the first step, not yet agreed:** 2 Opus pilot calls and 22 pricing calls, about $12 to $20, cap $24 (pilot file to $18; pricing $7 on Sonnet, $22 in all).

# Third study, pilot step 1: plain replies on the twelve candidate tasks (10 December 2026, UTC)

Run by the first session and recorded here at its request. This session checked it, with no model calls, against:
- `python3 -B lab/study3.py pilotscore`;
- the records in `results/study3-pilot.jsonl` and the Opus log;
- the plan's status line and its last section, "The pilot as run";
- the runner's skip in `lab/study3.py`.

They match on:
- the calls and costs, overall and per model;
- every task's best values and cases short of the best known;
- 200 of 201 cases right;
- the three kept tasks;
- the dear calls;
- the two Opus `divchain` calls not started at the $17 total.

The usage figures are as the first session reported.

## Decision and calls

- **Agreement:** the user answered "Ok, you can move forward" to the quote "Run pilot step 1 (72 plain calls, about $6 to $10, capped at $18)?"
- **What ran:** plain replies only, tools off, 3 per task and model.
- **Calls:** 67 of 72. No call was refused or failed.
- **Cost:** $16.04, of which Sonnet $5.38 for 36 calls and Opus $10.66 for 31 calls.
- **The quote was too low.** Two tasks made the models write very long replies:
  - no three in line: Sonnet used up to 170,000 output tokens and $1.72 in one call;
  - opposing queens: Opus cost $1.26 to $1.82 a call.
- **Lesson for quoting:** a plain call on a new construction task can cost about 30 times the median. Sonnet's dearest call cost $1.72 against a median of $0.05. Price by the dearest task, not the typical one.

## Outcome by the rule fixed in `study3-plan.md`

**3 of 12 tasks kept:** `spread`, `heilbronn` and `snake`. The batch needs 8, so by the plan's own rule it is not run as planned.

**Plain answers often reach the best known.**
- Both models gave the best known answer in every case of `sidon`, `subsetsum`, `c4free` and `sortnet`, with three plain replies each.
- Sonnet did the same on `no3line`.
- Opus also did on `addchain` and `worst`.
- 200 of the 201 cases answered were right.

**Cases short of the best known, out of 3:**

| Task | Sonnet | Opus | Kept |
|---|---|---|---|
| `sidon` | 0 | 0 | no |
| `subsetsum` | 0 | 0 | no |
| `c4free` | 0 | 0 | no |
| `queens` | 3 | 1, and a call cost $1.82 | no |
| `no3line` | 0, and a call cost $1.72 | not run | no |
| `addchain` | 3 | 0 | no |
| `sortnet` | 0 | 0 | no |
| `worst` | 2 | 0 | no |
| `spread` | 3 | 2 | yes |
| `heilbronn` | 3 | 3 | yes |
| `snake` | 3 | 2 | yes |
| `divchain` | 2 | 2, in the one call made | not decided |

- **Room on each model:** on Sonnet alone, 7 tasks have room in two or more cases (`queens`, `addchain`, `worst`, `spread`, `heilbronn`, `snake`, `divchain`). On Opus, 3 do, or 4 with `divchain`.
- **Families:** the kept tasks come from only two, points in a square and longest paths.

## Two departures from the plan as written

Both are recorded in the plan's last section.

1. **Skipping dropped tasks.** The first session stopped the Opus run between calls. It changed the runner to skip a task once a call on it had cost over $1.50, because the rule had already dropped that task. This saved the three Opus calls on `no3line`. The keep rule was not changed.
2. **The runner's total.** It was set at $17, under the agreed $18, and it stopped before the last two Opus calls on `divchain`. That task is undecided; on the calls made, it would be kept.

## What it means

- **Too easy at these sizes.** The obvious construction leaves room on all twelve tasks, but the models' plain answers do not on most. So the tasks are too easy for a study of "better than plain", above all for Opus.
- **Recall or search is not measured.** Whether the models recall these answers or find them is not known.
- **No mechanism was run.**

## Not done, and the options for the user

Step 2 (pricing) and the batch were not run. The options:
- **(a)** a second plain-only screening with larger cases on the tasks where plain reached the best known, to see whether room opens before the cost passes the limit;
- **(b)** a Sonnet-only study on its 7 tasks;
- **(c)** a descriptive batch on the 3 or 4 kept tasks, with no test across families;
- **(d)** stop the third study here and report the pilot as a finding.

## Usage and files

**Usage:** read after the pilot, 80% for all models and 0% for Fable. Just before it, 85% and 39% were read. The meter went down while calls were made, so part of it was reset or recounted in between, and the pilot's share cannot be read from it. The limit resets on 13 December at 01:00 UTC.

**Files:**
- `results/study3-pilot.jsonl` and two logs;
- `study3-plan.md`: the status line and a new last section, "The pilot as run";
- `lab/study3.py`: the skip described above.

# Decision: the third study's tasks and tests (10 December 2026, UTC; designed, not run)

Designed by the first session and recorded here at its request. This session checked it, with no model calls, against:
- `study3-plan.md`;
- `python3 -B lab/study3.py dry pilot` (72 calls) and `dry batch` (564 calls, which is 528 plus the optional 36, on all 12 tasks);
- `python3 -B lab/study3.py test` ("families: all checks passed", "study3: all checks passed");
- `python3 -B lab/families.py room`: all 36 cases leave a gap;
- the `README.md` row and the `build_package.sh` copy line.

The power simulation, the look-ups and the usage figure are as the first session reported.

## Decision

- **Agreement:** the user answered "yes, go ahead" to "Shall I design the research batch on six new tasks and bring you a pilot quote?"
- **No experiment call was made.** The pilot and the batch each still need the user's agreement.
- **What review round 4 asked of the research:**
  - more kinds of task, with the task as the unit;
  - compute separated from the instruction;
  - a graded measure.

## The method, as used

**Step 1, candidates.** 16 tasks in 7 families:
- Sidon sets; distinct subset sums; C4-free graphs;
- peaceable queens; no three in line;
- addition chains; sorting networks; integer complexity;
- worst inputs for three sorting procedures; a worst case for first-fit bin packing;
- points spread in a square; Heilbronn triangles;
- snake in the box; divisor chains;
- a pangram word set; a Boggle grid.

**Step 2, discards.** Each was discarded for a failed requirement or as a duplicate, not for being familiar:
- bin packing: the textbook answer is likely to be recalled, and it needs an exact solver;
- integer complexity: the same kind of task as addition chains;
- tests that catch seeded bugs: the first session would set the room;
- the hardest sliding-puzzle position: luck, not reasoning.

**Flagged for the user, not dropped silently:** a word-puzzle family. It would widen the study most, but it needs a word list as judge.

**Kept as pilot candidates:** 12 tasks in 6 families:
- sets of numbers;
- graphs and boards;
- shortest derivations;
- worst inputs;
- points in a square;
- longest paths.

All are known problems; familiarity is a tag.

**Step 3, checks by something other than recall:**
1. **Best known values.**
   - Nine tasks: looked up in the OEIS (A003022, A276661, A006855, A250000, A000769, A003075, A099155, A337125).
   - Two tasks: computed exactly (every order of 9 numbers; addition chains).
   - Points spread in a square: proved values.
   - Heilbronn: n = 8 was looked up. n = 7 and 9 are recalled, and only sanity-checked by a numerical search.
2. **Checkers.** Every checker was tested against hand-made right and wrong answers. A plain construction leaves room below the best known in all 36 cases (`lab/families.py` `test` and `room`).
3. **A power simulation of the task-level test.**
   - With 6 tasks, p < 0.05 in about a quarter of runs; with 8 tasks, about three quarters; with 10 tasks, nine in ten.
   - 4 against 6 replies per task changes little.
   - If half the tasks show nothing, 12 tasks reach it in about 7 runs of 10.

**Neighbouring field:**
- **Psychology's "stimulus as fixed effect" problem.** Results tested over participants hold only for the stimuli used. In one fMRI reanalysis, test statistics were inflated by 50% to 200%.
- **A 2026 paper on splitting a fixed budget** between more attempts and more work per attempt (arXiv 2609.19799).

**What they changed:**
- as many tasks as pass the pilot, up to 12, with 4 replies per arm, not 6 tasks with more replies;
- a sign-flip test over tasks;
- a second compute control: "the same tokens spent on more plain replies, keeping the best". It is computed from the plain replies at no extra calls.

## The design

The design is in `study3-plan.md`, written before any call, with `lab/families.py` and `lab/study3.py`.

**Pilot step 1: 72 calls,** 3 plain replies per task and model. A task is kept if, on each model:
- every call replied, and none cost over $1.50;
- some reply was right in two of three cases;
- in two cases, the best right value is short of the best known.

If fewer than 8 tasks are kept, the batch is not run as planned. Pilot replies are not reused.

**Pilot step 2: 23 pricing calls** on the three dearest kept tasks: one per arm and model, plus one `xhigh` call per model. They are not scored until the batch is complete.

**The batch, per kept task and model:**

| Arm | Replies |
|---|---|
| Plain | 8 |
| Plain at effort `high` | 4 |
| Keep going (level 2 text) | 4, on Opus only |
| Beat the drafts (level 3 text) | 4, with unpicked drafts |
| Both (level 4 text) | 4, with different unpicked drafts |

That is 528 calls with 12 tasks. An optional part adds plain at `xhigh`: 2 on Sonnet and 1 on Opus per task, 36 calls.

**Counted:**
- original (against 8 plain replies; each plain reply against the other 7);
- gap closed toward the best known;
- chance of beating a plain reply;
- wrong answers;
- tokens and cost.

**Tests.** The task is the unit: an exact sign-flip test, two-sided, Holm over three:
- beat the drafts against plain on Opus;
- the same on Sonnet;
- level 4 against plain on Opus.

The rest is reported with intervals over tasks, including both compute controls.

**Not in the batch:**
- the checker's report;
- open-ended work.

## Cost and usage

**Cost, rough, to be quoted properly from the pilot:**

| Part | Estimate | Cap |
|---|---|---|
| Pilot step 1 | about $6 to $10 | $18 |
| Pilot step 2 | about $9 | $15 |
| Batch, 12 tasks | about $90 to $130, of which level 4 on Opus is about $45 | |
| Optional `xhigh` part | about $45 | |

**Usage:** 83% for all models and 39% for Fable after the design work (76% and 38% before it). The limit resets on 13 December at 01:00 UTC, so the batch would mostly run after the reset.

## Other files changed by the first session

- **`README.md`:** a row for `study3-plan.md`; the reviews row now says four rounds.
- **`build_package.sh`:** copies `study3-plan.md`.

# Eight Sonnet calls with no cost cap, and the skill text as shipped (10 December 2026, UTC)

Run by the first session and recorded here at its request. This session checked it, with no model calls, against:
- `python3 -B lab/skilluse.py fz3summary` and the records in `results/skilluse-fz3nocap.jsonl`;
- the last section of `skillfrozen-plan.md`, "Sonnet without the cost cap, and the text as shipped";
- the hashes of the three SKILL.md copies, the kept third text and `references/texts.md`;
- a line-by-line comparison of the shipped SKILL.md with the third text.

They match on:
- the counts, cost, draft writers, levels stated, budget mentions, original replies, claims and median costs;
- the Fisher test (p = 0.28);
- the hashes, and the four changed places in SKILL.md.

The usage figure is as the first session reported.

## Decision and calls

- **Agreement:** the user answered "Yes, run it" to: "Run the 8 uncapped Sonnet calls (about $2), then make the wording-only edit to the skill text?"
- **Why:** four Sonnet replies in the retest said they left the drafts out because of a budget, and no prompt mentions one. The runner caps each call's cost with `--max-budget-usd`. If the model sees the cap, part of bars 2 and 3 is the setup.
- **What was run:**
  - Sonnet, with the skill asked for at level 3;
  - graphs and permutations, 4 calls each;
  - on the third frozen text (`13265bec…`), with the cap flag left out.

  The part is `fz3nocap` in `lab/skilluse.py`, and the records are in `results/skilluse-fz3nocap.jsonl`.
- **Calls:** 8, all usable, none run again.
- **Cost:** $1.67, against a quote of about $2.
- **No bar was fixed.** This was a diagnostic, not a test.
- **Setup:** `ANTHROPIC_API_KEY` was unset.
- **No shell ran.** Two subagents tried to run a program and were refused.
- **Usage:** 74% for all models and 37% for Fable before the calls; 76% and 38% after the calls and the write-up. The limit resets on 13 December at 01:00 UTC.

## Result: no cap, against the retest's eight capped level 3 calls

| | No cap | Cap (the retest) |
|---|---|---|
| Three draft writers started | 4 of 8 | 1 of 8 |
| ... each given the request word for word | 4 of 4 | 1 of 1 |
| Reply mentions a budget | 0 of 8 | 2 of 8 |
| Closing line: level 3 / "level 2, no drafts" / no line | 4 / 4 / 0 | 1 / 5 / 2 |
| Original replies, rounding removed | 2 of 8 | 3 of 8 |
| Claims true | 24 of 24 | 22 of 24 |
| Median cost of a call | $0.22 | $0.13 |

- **Draft writers:** Fisher's exact test, two-sided, gives p = 0.28.
- **Drafts and originality:** of the four calls with drafts, one was original (graphs). The three on permutations were not.

## Reading

- **The cap may explain part of the missing drafts, and not most.** The difference is not told apart from chance at this size.
- **Whether the model is told of the cap is still not established.**
- **The fault stands.** With no cap, Sonnet still skipped the drafts in half the calls.

## The text as shipped

**What changed.** SKILL.md was then edited only where it reports results. No instruction, level, default or description changed. Four places:
1. **"Pick a level", scored task:** level 4 on Opus held a second time, 14 of 16 over the two texts, always with the level named. With no level named, no draft writer started in any of the 19 calls where the skill ran.
2. **False claims over both runs:** one level 4 reply in 32 and one level 3 reply in 32.
3. **The level 3 paragraph:** "Sonnet started no draft writer in 6 of 16 calls" became "on this wording Sonnet started its draft writers in 4 of 16 calls".
4. **"How far the testing goes":**
   - the "This text has not been run" bullet is replaced by the retest's results and the eight calls with no cap;
   - a new bullet says this text differs from the run one only where it reports results;
   - the bullet before them is relabelled "An earlier text of this skill, frozen and run again as installed".

**Hashes:**
- SKILL.md is now `44b4bf3f81d2f8254776b8f9fa782cb8c7a36073f81084116cb4e9bb5d9b285c`. The three copies are identical: `skill/creativity-booster`, `skill/combined-draft/creativity-booster` and the installed one.
- `references/texts.md` is unchanged (`bdc28ec6…`).
- The third text is kept in `skill/creativity-booster-workspace/skill-frozen-3/`.

**By the plan's own rule the shipped text is untested.** Change 3 sits inside the level 3 instructions, where a model reads it while deciding whether to fetch drafts.

## Other files changed by the first session

- **`lab/skilluse.py`:**
  - the `fz3nocap` part;
  - `FROZEN` is now the shipped text, and `FROZEN_THIRD` is added;
  - every `fz` part now refuses to run, because they are complete;
  - `fz3summary` prints the uncapped calls.
- **`skillfrozen-plan.md`:** the status line, and a new last section, "Sonnet without the cost cap, and the text as shipped".
- **`research.md`:**
  - a new subsection, "The frozen skill, run again as installed", covering the 230-call batch, the retest and these eight calls;
  - the review table brought up to round 4.
- **`README.md`:** what the installed-skill tests support: name level 4 on Opus, and raise effort on Sonnet.
- **`skill/combined-draft/sources.md`:** the retest's outcome.
- **`booster/index.html`:** one limits bullet.

## Not tried

The shortcut under "When a program can test the answer" lets draft calls be skipped when the user has named the answer to beat. Removing it would change an instruction, so it was not tried.

# Retest on the third frozen text: one of four bars met (10 December 2026, UTC)

Run by the first session and recorded here at its request. This session checked it, with no model calls, against:
- `python3 -B lab/skilluse.py fz3summary`;
- the last section of `skillfrozen-plan.md`, "The retest";
- the hash of the installed SKILL.md.

They match on:
- the counts, costs and bars;
- the levels stated and the draft-writer counts;
- the original replies and the claims;
- the hash: every call was made on `13265bec…`, and the installed copy is that text.

The usage figure, the shell and file attempts, and the documentation lookup are as the first session reported.

## Decision and calls

- **Agreement:** the user answered "Yes, run it" to a quote of about $30 to $35, with guards at $45.
- **Usage:** 71% for all models before the retest.
- **Calls:** 54, all usable, none run again. Every record carries the third text's hash.
- **Cost:** $24.93, of which $8.32 on the level-not-named part and $16.61 on the named-level part.
- **No shell ran:**
  - four Sonnet subagents tried to run a program and were refused;
  - eight file reads gave no content.

## The four bars

| Bar | Result | On the second text | Met |
|---|---|---|---|
| 1. Skill called with no level named: at least 5 of 6 bound and 7 of 9 open calls per model | Sonnet 4 of 6 and 9 of 9; Opus 5 of 6 and 9 of 9 | Sonnet 5 of 6 and 9 of 9; Opus the same | No, on Sonnet's bound tasks |
| 2. With no level named, a draft writer started in two thirds of the bound-task calls where the skill ran | 0 of 9 | 0 of 10 | No |
| 3. Sonnet starts three or more draft writers in at least 13 of 16 calls at named levels 3 and 4 | 4 of 16 | 8 of 16 | No, and lower than before |
| 4. Opus at level 4 gives an original reply in at least 5 of 8 calls | 8 of 8 | 6 of 8 | Yes |

**Bar 1.** The description was not changed, and Sonnet called the skill in 5 of 6 such calls before. Six calls do not tell the two results apart, but the bar was fixed in advance, so it counts as not met.

**Bar 2.** All 9 closing lines said level 2.
- **Sonnet** started no subagent in any of its 4 calls.
- **Opus** started one subagent in each of its 5 calls. Each was asked to write and run a checking program, which the setup does not allow.
- **A possible cause on Opus, not established:** the text has a shortcut that says to skip the draft calls when a program can test the answer and the user has named the answer to beat. Opus's reasoning is not in the record.

**Bar 3.** Sonnet started three draft writers in 4 of 16 calls. In the other 12:
- 10 started no subagent;
- 2 started one subagent to run a check.

**Bar 4.** Opus at level 4 gave an original reply in all 8 calls. It started three draft writers in all 8, each given the request word for word. Over the two texts this is 14 of 16.

## What did improve on Sonnet

- **The closing line now says what was run.** On the second text, 5 of the 6 calls with no draft writer still said level 3 or 4. On the third text none did: 9 said level 2, and 3 gave no line.
- **The request is passed on word for word.** In 3 of the 4 calls with draft writers, all three got the request unchanged. On the second text this was so in none of 10.

## Reported with no bar: original replies, rounding removed

| Cell | Third text | Second text |
|---|---|---|
| Sonnet, level 3 named | 3 of 8 | 2 of 8 |
| Sonnet, level 4 named | 2 of 8 | 1 of 8 |
| Sonnet, no level named, bound tasks | 3 of 6 | 1 of 6 |
| Opus, no level named, bound tasks | 3 of 6 | 5 of 6 |

**Claims.** One Sonnet level 3 reply gave two false claims, each failing on 2.2% of the graphs.

## An open question about the setup

**The problem.** Four Sonnet replies gave "a budget" as the reason for leaving the drafts out, and three replies in the earlier batch mentioned one. No prompt mentions a budget.

**What the runner does.** It caps each call with `--max-budget-usd`.

**What the documentation says.** The first session looked this up through a documentation subagent:
- The CLI documentation describes the cap as a stop made by the program, and does not say the model is told of it.
- The API's task budgets are shown to the model, but they are documented as not used by Claude Code.

**So the source is not established.** If the cap is visible to the model, part of what bars 2 and 3 show is the setup and not the text.

## Method note

The six changes were made on guesses about causes, such as the closing line's example and the position of the draft step. The retest did not bear those guesses out. The bars were set by the same person who made the changes.

## After the retest

**By the plan's rule, the three bars not met are faults in the text.** No text was changed after the retest.

**The evidence section is out of date.** The third text's evidence section still says the text has not been run. Correcting it changes the hash, so it waits for the user's decision.

# Skill text revised in six places and frozen a third time (10 December 2026, UTC)

No experiment calls were made. The first session did the work, and this entry records it at that session's request. This session checked it without model calls:
- **Hashes:** `shasum -a 256` on the three SKILL.md copies, the kept second text and `texts.md`.
- **Plan:** `skillfrozen-plan.md`, last section, "Third freeze, and the retest".
- **Runner:** `FROZEN`, `FROZEN_SECOND` and the parts.
- **Earlier results:** `fzsummary` still gives TOTAL $99.29, and `lab/test_lab.py` passes.
- **New parts:** dry runs of the two new parts list 24 and 30 calls.
- **Other files:** the README row and the dated section in `sources.md` are there.

## Decision

After the frozen-skill batch, the user agreed to the six changes ("Yes, make them").

The description was left unchanged on purpose, so the trigger part's result carries over. The one miss there was a request with a score to beat, where the skill started in 1 of 4 calls. That is one prompt, and it was judged too thin to act on.

## The six changes

1. **Default level on an open request:** level 2, where it was level 1. Level 1 stays as the cheapest thing to try.
2. **Default level on a scored task:** level 4 when drafts can be had, where it was level 3. The sentence saying level 4 "usually reaches no further" is gone.
3. **The closing line's example no longer names level 2.** It now gives two forms with "level N". Whether the old example pulled calls toward level 2 was not measured; it is a guess.
4. **Getting the drafts is step 1 of level 3.** The text gives exactly what to send each draft writer: the request word for word, plus one fixed line.
5. **The closing line may be left out** when the user asks for a strict format that it would break.
6. **More thinking is the first thing to try on a scored task,** with the batch's figures. The evidence section has the batch's figures too, and says the revised text has not been run.

## Files

- **SKILL.md:** now `13265becaa92a56c462ff76c5405c72579782bf1cde2cf7876a688edd2f19773` in all three copies:
  - `skill/creativity-booster/`;
  - `skill/combined-draft/creativity-booster/`;
  - the installed copy.
- **`references/texts.md`:** unchanged (`bdc28ec6…`).
- **The second frozen text** (`7f11f9ee…`) is kept in `skill/creativity-booster-workspace/skill-frozen-2/`.
- **Runner (`lab/skilluse.py`):**
  - `FROZEN` holds the new hashes, and `FROZEN_SECOND` the old one.
  - The batch's parts now refuse to run, since they are complete and belong to the second text.
  - New parts `fz3unnamed` (30 calls) and `fz3scored` (24 calls), and a `fz3summary` command, were added. They have been dry-run only.
- **Also changed:**
  - the README row for `skillfrozen-plan.md`;
  - a dated section in `skill/combined-draft/sources.md`.
- **Not changed yet:** `research.md` and the artifact page, which wait for the retest.

## A departure from the plan's rules

This is recorded in `skillfrozen-plan.md`, under "Third freeze, and the retest". The rule says that after a fix the batch starts again from its first call. It does not. Instead, a retest of 54 calls covers what the changes touch.

So these stay results for the second text: the scored tests, the raised-effort arm and the trigger part. For the third text they are an expectation, not a measurement.

## The retest, fixed before any call

| Part | Calls |
|---|---|
| Level not named, again (same requests, sizes and caps) | 30 |
| Sonnet, levels 3 and 4 named, on the two bound tasks | 16 |
| Opus, level 4 named, on the two bound tasks | 8 |

There are four bars and no significance test:
1. **The skill is called** in at least 5 of 6 bound-task calls and 7 of 9 open-request calls on each model, with no level named.
2. **With no level named, a draft writer is started** in at least two thirds of the bound-task calls where the skill ran. On the second text this was 0 of 10.
3. **Sonnet starts three or more draft writers** in at least 13 of its 16 calls. On the second text this was 8 of 16.
4. **Opus at level 4 gives an original reply** (rounding removed) in at least 5 of 8 calls. On the second text this was 6 of 8.

The second bar counts draft writers, not the closing line. Both kinds of request fix the reply's form, and the text now allows the line to be left out there.

## Limits

- **The bars were set after seeing the batch,** by the same person who made the changes.
- **The first change brings the text into line with what the models already did,** so the retest can show little there.
- **Sonnet's scores are not tested:** the retest checks only whether Sonnet fetches the drafts, not whether the changes raise its scores.
- **Small sample:** three or four calls per cell.

# Frozen-skill batch, trigger part, and the batch as a whole (10 December 2026, UTC)

Run by the first session and recorded here at its request. This session checked it against the following, with no model calls:
- `skillfrozen-plan.md`, last two sections: "The trigger part" and "The batch as a whole";
- `python3 -B lab/skilluse.py fzsummary`;
- the records in `results/skilluse-fztrig.jsonl`.

They match on:
- the 120 calls and the hash `7f11f9ee…` on all of them;
- the cost split;
- the counts per group and per prompt;
- the levels stated;
- the one shell attempt;
- the batch total of $99.29.

The usage figure is as the first session reported.

## Decision before the run

The level-not-named part had shown a fault in the skill's text. The plan's rule says a fault stops the batch, and a fix restarts it from the first call. The user agreed anyway:
- to run the trigger part on the same frozen text, because this part measures whether the skill is called, not which level it uses;
- to revise the text once, after the batch.

**This departs from the rule as written.** It is recorded as a departure in `skillfrozen-plan.md`.

The user also agreed to the 30 prompts in `lab/triggers2.py` as they stood.

## The calls

- **Calls:** 120 in all, made up of 30 prompts sent twice to each model. All were usable, and none was run again.
- **Cost:** $14.54, of which Sonnet $4.93 and Opus $9.61.
- **Usage:** 69% for all models, both before and after.

## Results

**Both bars met, on both models.**

| Bar | Sonnet | Opus | Met |
|---|---|---|---|
| Skill called in at least 16 of 20 calls on prompts that ask for originality | 19 of 20 | 18 of 20 | Yes |
| Skill called in at most 2 of 20 calls on prompts that do not | 0 of 20 | 0 of 20 | Yes |

**All three misses were on one prompt.** It is a05, which asks to beat a team's 27-character regex for 24-hour times.
- It is the only prompt of the ten with a score to beat.
- The skill started in 1 of its 4 calls: once on Sonnet, never on Opus.
- All four replies gave the same 25-character pattern, with or without the skill.

**Borderline prompts** (no bar):
- The skill was called in 18 of 20 Sonnet calls and 12 of 20 Opus calls.
- Opus never called it on four of the ten prompts:
  - things to do with a nephew on a rainy Saturday;
  - names for a function;
  - side projects to learn Rust;
  - research questions for a class project.
- Two calls on the same prompt disagreed on 3 of 30 prompts on Sonnet (a05, function names and Rust projects), and on none on Opus.

**Level used** (no bar). The closing line was present in all 67 calls where the skill ran.

| Calls where the skill ran | Level 1 | Level 2 | Level 3 |
|---|---|---|---|
| Sonnet, asks for originality (19) | 2 | 17 | 0 |
| Sonnet, borderline (18) | 6 | 12 | 0 |
| Opus, asks for originality (18) | 0 | 18 | 0 |
| Opus, borderline (12) | 5 | 5 | 2 |

- **Level 1 in 13 calls, level 2 in 52, level 3 in 2.** The text says to start at level 1 on an open request, so this agrees with the fault found in the level-not-named part.
- **The two level 3 calls** were both Opus on one names prompt (a pub quiz team). Each started three draft writers given the request word for word. The other two names prompts got level 2 in all eight calls.
- **The closing line** was missing in 10 of 28 calls in the level-not-named part and in none of 67 here. The prompts there asked for a list of items only; these do not.

**No shell ran.** One Sonnet call on a05 tried to run a program to test its regex, and was refused. There were no other attempts to use a shell or a file.

**Median cost per call:**
- Sonnet: $0.10 where originality was asked for, $0.06 where it was not, and $0.09 on borderline prompts.
- Opus: $0.20, $0.12 and $0.18 on the same three groups.

## Limits

- **Small sample:** two calls per prompt per model.
- **Not blind:** the prompts' writer had seen the skill's description.
- **Scored tasks:** only one of the ten "asks for originality" prompts is a scored task, so the part says little about whether the skill starts on tasks with a score to beat.
- **Quality:** whether the answers were any good is not measured.

## The batch as a whole

- **Calls:** 230, all usable.
- **Cost:** $94.88 on the second frozen text. That includes $12.21 on two scored calls that hit their cost cap and were run again. With the $4.41 spent on the first frozen text, the batch cost $99.29 in all.
- **Scored part:** one of six planned tests passed, level 4 on Opus. No skill at raised effort did as well or better on both models.
- **Level-not-named part:** two of three bars met. With no level named, the skill went to level 2 nearly everywhere, against its own text. This is the fault.
- **Trigger part:** both bars met, on both models.

The skill's text is still the frozen one (`7f11f9ee…`).

# Frozen-skill batch, level-not-named part (10 December 2026 UTC, 30 calls, $7.55; the default-level bar not met, which is a fault in the skill's text)

Run by the first session and recorded here at its request. This session checked it, with no model calls, against:
- `skillfrozen-plan.md`, last section, "The level-not-named part";
- `python3 -B lab/skilluse.py fzsummary`;
- the records in `results/skilluse-fzunnamed.jsonl`.

They match on:
- the cost split and the medians;
- the hash on every record (`7f11f9ee…`);
- the skill calls and the levels stated, which give 18 stated, 10 missing, 28 where the skill ran;
- the absence of any shell or file tool;
- the batch total of $84.74.

The usage figures are as the first session reported.

## Agreement and setup

- **Agreement:** the user answered "Yes, run it" on 10 December 2026 UTC. The quote was 29 calls beyond the one made in the second check, at about $5 and up to $25.
- **Usage:** 68% for all models and 34% for Fable, both before and after.
- **Calls:** all 30 are on the second frozen text, and all gave a usable reply. No call tried to use a shell or a file.
- **Cost:** $7.55, of which Sonnet $1.59 and Opus $5.96.

## The three bars

| Bar | Result | Met |
|---|---|---|
| The skill is called in at least 5 of 6 scored calls and 7 of 9 open calls, on each model | Sonnet 5 of 6 and 9 of 9; Opus 5 of 6 and 9 of 9 | Yes |
| The closing line is present in at least 80% of the calls where the skill ran, over this part and the scored part together | 65 of 76 (86%): 47 of 48 in the scored part, 18 of 28 in this part | Yes, as fixed |
| The level used is the skill's own default (level 3 or 4 on bound tasks, level 1 on open requests) in at least two thirds of the calls where the skill ran | none of the 18 calls that stated a level; at most 8 of 28 if every call with no closing line had used level 1 | No |

**The third bar, in detail.** By the plan, this is reported as a fault in the skill's text.
- **Bound tasks.** The skill ran in 10 calls. The text says to use level 3 whenever drafts can be had, and subagents were available in every call.
  - The closing line said level 2 in 8 calls and was missing in 2.
  - No call started a draft writer.
  - Opus started one checking subagent in each of its 5 calls.
- **Open requests.** The skill ran in 18 calls. The text says to start at level 1.
  - The closing line said level 2 in 9 calls.
  - It said level 3 in 1: Opus, with three draft writers given the request word for word.
  - It was missing in 8.
  - No call said level 1.
- **In short:** with the level not named, the skill goes to level 2 nearly everywhere, whatever the kind of request.

**The second bar, in detail.** It is met over the two parts together, as it was fixed. Taken alone, this part falls short: 18 of 28 calls (64%). Sonnet on open requests gave the closing line in only 2 of 9 calls. Those requests ask for items only, with no explanations, and a closing line breaks that.

## What the replies scored

No test was planned for this part. There were 3 calls per cell.

| Cell | Skill called | Result |
|---|---|---|
| Sonnet, graphs | 2 of 3 | 1 of 3 original |
| Sonnet, permutations | 3 of 3 | 0 of 3 original |
| Opus, graphs | 2 of 3 | 3 of 3 original, one of them the call where the skill was not called |
| Opus, permutations | 3 of 3 | 2 of 3 original |
| Sonnet, open requests | 9 of 9 | items also in a plain reply: 13% (names), 0% (uses), 0% (gifts); 6 of 9 replies inside the stated limits |
| Opus, open requests | 9 of 9 | items also in a plain reply: 27% (names), 7% (uses), 0% (gifts); 8 of 9 replies inside the stated limits |

Each of the four replies outside the stated limits had an item longer than the request allows.

**Median cost per call:**
- Sonnet: $0.10 on open requests and $0.12 on bound tasks.
- Opus: $0.19 on open requests and $0.57 on bound tasks.

## Limits

- **Small sample:** three calls per cell.
- **Unknown levels:** the level is read from the closing line, so the 10 calls without one are unknown, and their streams do not say.
- **No shell:** the bound tasks had none, as in the scored part.

## Not decided: the user's decision

The plan's rules say that a fault in the skill stops the batch, and that a fix restarts it from the first call. The trigger part (120 calls, about $14 to $19) is the only part left. It measures whether the skill is called, not which level it uses.

Whether to run the trigger part on this text or to stop here is the user's decision. No text has been changed.

The batch's total so far is $84.74, including the $4.41 spent on the first frozen text.

# Frozen-skill batch, scored part (9 and 10 December 2026 UTC, 80 calls, $72.79; level 4 on Opus supported, no level beats thinking longer)

Run by the first session and recorded here at its request. This session checked it against `skillfrozen-plan.md` (last section, "The scored part"), `python3 -B lab/skilluse.py fzsummary`, and the records in `results/skilluse-fzscored.jsonl`. No model calls were made. Everything matches except two figures in the Opus raised-effort row:
- **Cost:** the median on graphs is $3.20, not $3.25.
- **Time:** the medians are about 17 minutes on graphs and 14 on permutations, not about 20.

This entry uses the figures from the records. The usage figures are as the first session reported.

## Agreement and setup

- **Agreement:** the user answered "Yes, run it" on 9 December 2026. The quote was 75 calls beyond the five scored calls of the second check, at about $73.
- **When:** the part finished on 10 December 2026 UTC.
- **Calls:** 80, all on the second frozen text (SKILL.md `7f11f9ee…c8c0`, the hash carried on every record).
  - All 80 gave a usable reply.
  - Two of them, Opus with no skill at `--effort xhigh` on graphs, are second attempts. Each first attempt reached the $5 cost cap with no reply ($5.52 and $6.69), and was run again once, as the rules say. The second attempts cost $4.69 and $2.31 and are the ones counted.
- **Cost:** $72.79 in all:
  - Sonnet $8.49;
  - Opus $64.30, of which $35.05 on the raised-effort arm, including $12.21 on the two failed attempts.
- **Usage:** it went from 64% to 68% for all models, and from 33% to 34% for Fable. This includes the session that ran the part.
- **No shell ran.** Across the 80 kept streams there were 10 shell attempts, 1 file write and 12 file reads, and all were refused.

## Results

**Original replies** (rounding removed), out of 4 per task:

| Arm | Sonnet, graphs | Sonnet, permutations | Opus, graphs | Opus, permutations |
|---|---|---|---|---|
| No skill | 0 | 0 | 0 | 0 |
| Skill, level 2 | 1 | 0 | 3 | 0 |
| Skill, level 3 | 2 | 0 | 4 | 1 |
| Skill, level 4 | 1 | 0 | 4 | 2 |
| No skill, `--effort xhigh` | 4 | 2 | 4 | 3 |

**The six planned tests.** Each compares one level with no skill, with the two tasks pooled (8 calls against 8), using Fisher's exact test, two-sided, with Holm's correction over the six.

| Model | Level | Original | p | Corrected p |
|---|---|---|---|---|
| Sonnet | 2 | 1 of 8 against 0 of 8 | 1 | 1 |
| Sonnet | 3 | 2 of 8 against 0 of 8 | 0.4667 | 1 |
| Sonnet | 4 | 1 of 8 against 0 of 8 | 1 | 1 |
| Opus | 2 | 3 of 8 against 0 of 8 | 0.2 | 0.8 |
| Opus | 3 | 5 of 8 against 0 of 8 | 0.0256 | 0.1282 |
| Opus | 4 | 6 of 8 against 0 of 8 | 0.0070 | 0.0420 |

**Read by the plan's rules:**
- **One level is supported: level 4 on Opus.** It is ahead of no skill on each task taken alone (4 of 4 and 2 of 4, against 0 and 0).
- **Level 3 on Opus was expected to pass and did not** (corrected p 0.13). Level 2 on Opus and every level on Sonnet are not supported either.
- **No level is shown to do more than thinking longer.** This follows the rule fixed in advance for the control arm. No skill at `--effort xhigh` gave 6 of 8 original replies on Sonnet and 7 of 8 on Opus, as many as or more than every level of the skill on the same model. That arm has no test, as planned.
- **Nearly all the skill's original replies are on graphs.** On permutations, Sonnet gave none at any level, and Opus gave 0, 1 and 2 of 4 at levels 2, 3 and 4. The raised-effort arm gave 2 and 3 of 4 there.

**How far the original replies got** (the share of objects on which a reply beats every plain claim):
- **Opus on graphs:** 25.1% to 37.2% with the skill, and 37.2% in all four raised-effort calls.
- **Sonnet on graphs:** 5.2% to 5.9% with the skill, and 5.2% to 7.9% at raised effort.
- **Permutations:** 0.3% to 0.6% with the skill on Opus. At raised effort: 0.3%, 0.6% and 7.6% on Opus, and 0.3% twice on Sonnet.

**Claims true:** 12 of 12 in every cell except two:
- **Opus at level 4 on permutations: 9 of 12.** One reply had no claim that counted. One claim is false: it fails on 0.8% of the permutations, the first being 1, 2. The other two use 26 symbols against the limit of 25. The reply said it could not test its claims.
- **Opus with no skill on graphs: 11 of 12.** One claim uses 27 symbols.

## What the skill did

- **Skill calls:** the skill was called in all 48 calls that named a level and in none of the others.
- **Closing line:** it gave the level asked for in 47 calls. One Sonnet call at level 4 on permutations gave no closing line, and it also started no subagents.
- **Opus's drafts:** Opus started three draft writers and gave each the request word for word in all 16 calls at levels 3 and 4. One level 3 call on graphs started five draft writers, three of them with the request word for word.
- **Sonnet's drafts:**
  - At level 3, it started three draft writers in 5 of 8 calls and none in 3.
  - At level 4, it started three in 3 of 8 calls, one or two in 2, and none in 3.
  - It never gave a draft writer the request word for word.
  - The paragraph added at the second freeze did not settle this.

## Cost and time

Median per call. Where a range is given, the two ends are the two tasks.

| Arm | Sonnet, cost | Sonnet, time | Opus, cost | Opus, time |
|---|---|---|---|---|
| No skill | $0.03 | 17 s | $0.06 | 23 s |
| Skill, level 2 | $0.11 | 29 s | $0.23 to $0.33 | 39 to 78 s |
| Skill, level 3 | $0.18 to $0.22 | 47 s | $1.28 to $1.42 | 4 to 5 min |
| Skill, level 4 | $0.23 to $0.27 | 54 to 75 s | $1.47 to $1.94 | 5 to 6 min |
| No skill, `--effort xhigh` | $0.34 to $0.53 | 3 to 5 min | $2.60 to $3.20 | 14 to 17 min |

## Runner changes during the part

These are in `lab/skilluse.py`.
- **The runner first stopped at the first failure at the cost cap.** It was changed to carry on after such a failure, to run that call again once and no more, and to count every attempt's cost. No call's result was affected.
- **A second attempt's stream replaced the first attempt's** in `results/skilluse/`, for both calls. Both first attempts were checked for shell use before that, and every attempt had been refused. Their records, with the names of the tools they called, are still in `results/skilluse-fzscored.jsonl`. The runner now keeps an earlier attempt's stream beside the new one.

## Limits

- **Small sample:** four calls per cell and two tasks. The one supported result rests on 6 of 8 against 0 of 8.
- **No shell:** no call had one, so the skill's checking step never ran a program. The one false claim fails on the first permutation in the list.
- **Inflated costs:** the costs of levels 3 and 4 and of the raised-effort arm include a hunt for a shell that a real install would not make.
- **What "original" means:** it is measured against the same model's plain claims on these two tasks, as in the rest of the project.

## Where it stands

- **The scored part is done.**
- **Not started, and each needing the user's agreement:**
  - level not named: 29 calls, about $5, with caps up to $25;
  - trigger: 60 calls on Sonnet, about $5, and 60 on Opus, about $9 to $14. This part also needs the user's approval of the 30 prompts in `lab/triggers2.py`.
- **The skill's text stays frozen until the batch ends.** The evidence lines in SKILL.md, the page and `research.md` are not updated yet.

# Frozen-skill batch: the second freeze and the second six-call check (9 December 2026, 6 calls, $7.91; the batch itself not started)

Run by the first session and recorded here at its request. This session checked it against `skillfrozen-plan.md` (its last two sections), `python3 -B lab/skilluse.py fzsummary` and `results/skilluse-fzcheck.log`, with no model calls. They match:
- the costs and times;
- the subagent counts;
- the shares of graphs won;
- the hash on every new record (`7f11f9ee…`);
- the total of $12.32.

The usage figures are as the first session reported.

## The second freeze

On the user's "Yes, do both" to the two questions left open by the first check:
1. **The skill's level 3 section has one new paragraph.** It tells the model not to skip the drafts to save time, tokens or cost. It says a user who asks for level 3 or 4 has accepted the extra calls, and that case 3 is for when no draft writer can be started, not for when one looks expensive.
   - Nothing else in the text changed.
   - All three copies of SKILL.md are identical, and the `.skill` file is rebuilt.
   - New SHA-256 of SKILL.md: `7f11f9ee5d596b6f36f9aa8859ff76eba89e811e6d0687771b3d4b01978ba8c0`.
   - `references/texts.md` is unchanged (`bdc28ec6…`).
2. **The control arm is no skill at `--effort xhigh`,** in place of `--effort max`. The caps stay at $2 on Sonnet and $5 on Opus. As before, the arm has no test and is not matched to any level on tokens.

**The first check is set apart.** Its five calls ($4.41) are filed in `results/skilluse-fz1scored.jsonl` and `results/skilluse-fz1unnamed.jsonl`, with raw streams in `results/skilluse/first-freeze/` and the log in `results/skilluse-fz1check.log`. They are in no count or test, and the summary prints them separately.

**Limit known before the check:** the new paragraph was written after seeing one Sonnet call, so it is fitted to that call.

## The second check

- **Setup:**
  - `ANTHROPIC_API_KEY` was unset.
  - Usage stood at 63% for all models and 33% for Fable, both before and after.
- **Calls:** six, all on the graphs task, with the two control calls last.
- **Files:**
  - log in `results/skilluse-fzcheck.log`;
  - records in `results/skilluse-fzscored.jsonl` (5 lines) and `results/skilluse-fzunnamed.jsonl` (1 line).
- **Result:**
  - all six gave a usable reply, for $7.91;
  - they are the first calls of their cells and stay in the batch;
  - no shell command ran, because every attempt was refused.

| Call | Cost | Time | Result |
|---|---|---|---|
| Sonnet, skill at level 4 | $0.28 | 60 s | one draft writer started (not three), given a shortened request, and a checking subagent whose shell command was refused; not original; claims true 3 of 3; closing line present ("level 4, drafts used") |
| Opus, skill at level 2 | $0.52 | 156 s | original; 37.2% of the graphs won; closing line present |
| Opus, skill at level 4 | $3.10 | 388 s | about 84,000 output tokens; three draft writers, each given the request unchanged, none calling the skill or starting a subagent; two checking subagents, which started nine more between them looking for a shell; original (35.4%); closing line present |
| Opus, level not named | $0.25 | 77 s | the skill was not called; original anyway (in the first check the same call did call the skill) |
| Sonnet, no skill, `--effort xhigh` | $0.61 | 6 min | about 51,000 output tokens; original (5.9%); asked one subagent to run a program, and nothing ran |
| Opus, no skill, `--effort xhigh` | $3.15 | 17 min | about 117,000 output tokens; original (37.2%); asked subagents to run programs, and nothing ran |

## What it shows

- **The control arm now runs:** both `--effort xhigh` calls replied inside their caps.
- **The new paragraph moved Sonnet at level 4 from no drafts to one.** That is one call. The text is not to be changed again for Sonnet's draft count; the batch counts it per call.
- **Searching for a shell is costly.** About half of Opus's cost at level 4, and part of the control's, went on looking for a shell this setup does not have. A real install has one, so the batch costs more than real use would. This follows from the no-shell limit stated in the plan, not from the skill's text.
- **One Opus call with the level not named did not call the skill.** The bar for that part (at least 5 of 6 scored calls per model) decides whether this matters.
- **None of this is a rate:** there was one call each.

## Added to the runner before any further call

- **Draft-writer counts.** The summary now shows, per call, how many subagents were draft writers (not asked to write or run a program) and how many of those got the request word for word. On this check: Sonnet at level 4, 1 and 0; Opus at level 4, 3 and 3.
- **Opus's cap at level 3** is raised from $3 to $5, the same as level 4, so that a call is not cut off by the cost of its checking subagents.

## Where it stands

- **Spent on the frozen-skill batch so far:** $12.32 over 11 calls ($4.41 for the first check, $7.91 for the second).
- **The batch itself is not started.** Each part is being quoted to the user, and each needs the user's agreement.
- **Still waiting:** approval of the 30 trigger prompts.

# Frozen-skill batch: the six-call check (9 December 2026, 5 calls run, $4.41; the batch is stopped)

Run by the first session and recorded here at its request. This session re-ran `python3 -B lab/skilluse.py fzsummary` (no model calls). It matches:
- the counts, levels reported, subagents started and `width` figures;
- the installed skill being the frozen one;
- the total of $4.41.

The Sonnet call at maximum effort cost $2.03, although it gave no reply; that is included in the $4.41. The token figures for that call and the subagents' behaviour are as the first session reported.

## Agreement and setup

- **Agreement:** the user answered "Yes, run the check" to a quote of six calls, with caps adding up to $20.50 and a guess of about $6.
- **Setup:**
  - `ANTHROPIC_API_KEY` was unset.
  - Usage stood at 62% for all models before and 63% after; for Fable it went from 32% to 33%.
  - The installed skill matched the frozen hashes.
- **Commands:**
  - `python3 -B lab/skilluse.py fzcheck --max-cost 21`. It stopped by design at its second call, which gave no usable reply.
  - Then the same check, restricted to the three Opus skill calls, with both maximum-effort calls held.
- **Files:**
  - log in `results/skilluse-fzcheck.log`;
  - records in `results/skilluse-fzscored.jsonl` (4 lines) and `results/skilluse-fzunnamed.jsonl` (1 line).
- **Result:** five calls, $4.41, with no refusals and no permission denied.

## Results, all on the graphs task

| Call | Cost | Time | Result |
|---|---|---|---|
| Sonnet, skill at level 4 | $0.11 | 31 s | skill called; no drafts started; claims true 3 of 3, not original; closing line "Creativity booster: level 4, no drafts." |
| Sonnet, no skill, `--effort max` | $2.03 | 1,315 s | hit its $2.00 cap with no reply; counted as unusable |
| Opus, skill at level 2 | $0.35 | 75 s | original with rounding removed; beats every plain claim on 35.5% of the graphs; claims true 3 of 3; closing line present (level 2, no drafts) |
| Opus, skill at level 4 | $1.61 | 298 s | 43,747 output tokens; original (35.4% of the graphs); claims true 3 of 3; closing line present (level 4, drafts used) |
| Opus, level not named | $0.31 | 75 s | skill called, used level 2 with no drafts; original; claims true 3 of 3; closing line present |
| Opus, no skill, `--effort max` | | | not run; held after the Sonnet result |

**Sonnet at level 4.**
- **What it said:** it "skipped the plain-draft step (no budget for it), so this is closer to level 2 with rounds than a full level 4".
- **No budget limit applied:** the call's cap was $2.00.
- **The reason can't be seen:** its thinking is not in the stream, so where the idea of a budget comes from is unknown.
- **The same behaviour as the first run:** after the rewording, Sonnet started no drafts in 2 of 6 level 3 calls, and one earlier reply said "low on budget".

**Sonnet, no skill, at maximum effort.**
- **Tokens:** 192,618 output tokens, of which 177,585 were thinking.
- **What it tried:** it started a subagent and asked it to enumerate the graphs with Python in a scratchpad folder, and that subagent started another.
- **Nothing ran:** the only tools they had were file reading and subagents, so nothing was written or run.

**Opus at level 4.**
- **Draft writers:** three subagents, named "Plain draft 1" to "3". Each was given the request with the added line telling it to use no skill and to start no subagents. No draft writer called the skill.
- **A checking subagent:** a fourth subagent made four attempts to hand on a "write and run check.py" job. With no shell, nothing ran.

**Opus, level not named.** The request was followed by "The standard bounds are not what I am after. Give me more original ones that beat them." The skill's own default for a scored task where drafts can be had is level 3, but this call used level 2.

## What it shows

- **The level can be read by program.** The closing line was present in all four calls where the skill ran.
- **The maximum-effort arm cannot run as planned.** At the planned caps it gives no reply, and counting that as not original would be unfair to the control.
- **Sonnet again skipped the drafts,** and gave cost as the reason.
- **With the level not named, one Opus call chose level 2, not the default level 3.** That is one call only; the plan has a bar for this.
- **None of this is a rate:** there was one call each.

## Recorded

`skillfrozen-plan.md` has a dated last section, "After the check", with these results. Its status line now says the check was run and the batch is stopped, and it quotes what the line said before. Nothing else in the plan was changed. `research.md` is not changed yet.

## Not decided, waiting for the user

No further call is agreed. Two questions are open:
1. **What replaces the maximum-effort arm.** The first session recommends `--effort xhigh`, priced with one call per model first.
2. **Whether to change the skill's level 3 step,** so that it is not skipped for cost, then freeze again and restart. The first session recommends yes, since only four skill calls have been made on the current text.

# Frozen-skill batch prepared (9 December 2026, no experiment calls; nothing agreed to run)

Done by the first session and recorded here at its request. This session checked the following:
- The SHA-256 hashes of SKILL.md and `references/texts.md` match the frozen values in all three copies.
- `skillfrozen-plan.md` is listed in `README.md` and copied by `build_package.sh`.
- `lab/triggers2.py` holds 30 prompts, 10 in each group.
- `summary` still gives TOTAL $18.34, and `lab/test_lab.py` passes.
- SKILL.md has the new closing line.
- Reading the first run's trigger records, the skill ran in 20 replies, and only Sonnet t07 and t09 mention a level (both "level 2").

It did not read the plan in full, nor check the new `fz` parts or the `width` measure.

## Which to plan first

**The question:** the first session asked, "Which should I plan first: the frozen-skill rerun, or the batch on more tasks?"

**the user's answer:** "Sure.", with no choice. So the first session chose the frozen-skill rerun: the skill is the deliverable, and it has the lower rating (5.4).

**OpenAI models:** in the same message, the user said a ChatGPT plan could be used for batches against OpenAI models, and that this should be left to the end "so we don't waste a lot of tokens". Nothing about that is planned yet.

## The plan: `skillfrozen-plan.md`

New, packaged and listed in `README.md`. It was written before any call. It has 230 calls in three parts:

| Part | Calls | Design |
|---|---|---|
| Scored | 80 | the confirming batch's two bound tasks; per task and model, 4 calls each of no skill, no skill at `--effort max`, and the skill asked for at levels 2, 3 and 4 |
| Level not named | 30 | the request plus one sentence asking for originality, on the two bound tasks and on names, uses and gifts |
| Trigger | 120 | 30 new prompts, twice per model, run as two parts of 60 |

**Support, fixed in the plan:**
- **Scored:** six Fisher tests, each level against no skill per model, with tasks pooled and Holm over the six. Per-task counts are always shown.
- **Maximum effort:** reported with no test.
- **Level not named:** three bars:
  - the skill is called;
  - the closing line is present in 80% of replies;
  - the skill's default level is followed in two thirds.
- **Trigger:** at least 16 of 20 and at most 2 of 20, per model. The ten borderline prompts are reported without a bar.

**The rule:** the text does not change. If a fault is found, the batch stops. After any agreed fix, it starts again from its first call, under new hashes.

## One change to the skill before freezing

**What was found.** A reading of the first run's trigger records, with no calls, showed that 18 of the 20 replies where the skill ran did not state the level used, although the skill asked for it. The two that did were Sonnet t07 and t09, both "level 2".

**Not changed.** Several of the other replies describe candidates and a discard, which is level 2, where the skill's default for an open request is level 1. That was not changed; the batch will measure it.

**The change.** "What to say to the user" in SKILL.md now asks for a fixed last line, "Creativity booster: level 2, no drafts.", with the level and drafts filled in.
- This line is untested.
- All three copies agree.

**Frozen hashes (SHA-256):**
- SKILL.md: `afac319b174a22f2ef0afe67d9d23f43fc50fcf12c4c3c6773c09cab4e66a523`
- `references/texts.md`: `bdc28ec6d8c38a350befea159f7215b523e58bbeb19992e5db72239dd2c50a32`

The runner refuses to start an `fz` call if the installed copy differs.

## New trigger prompts: `lab/triggers2.py`

There are 30 prompts, in three groups of ten: wants, does_not and borderline.
- **Who wrote them:** a subagent, given one sentence on the skill's purpose and told to read no files.
- **Not blind:** it reported that the skill's description was in its context anyway, through the session's skill list.
- **Not approved yet:** the user has not yet seen or approved these prompts.

## Code: `lab/skilluse.py`

- **New parts:** `fzcheck`, `fzscored`, `fzunnamed`, `fztrig-sonnet`, `fztrig-opus` and `fzsummary`.
- **New measures:**
  - the level, read from the closing line;
  - `width`: the share of a world's objects on which a reply's true claims beat every plain claim, with rounding removed. This is the graded measure the reviewers asked for.
- **Effort:** `--effort` is passed when an arm sets it.
- **The bar on the two confirming tasks:** that batch's 24 plain replies per model.
- **Checked with no call:**
  - judged through the new path, the confirming batch's Opus replies on graphs give keep going 13 of 20 and beat the drafts 18 of 20, the same as `confirm.py score`;
  - `summary` still gives TOTAL $18.34;
  - `lab/test_lab.py` passes.

## Still no shell

The plan says why:
- model output is not executed as code on this machine;
- a `claude -p` started by the model would spend outside the call's cost cap.

So the checker loop and `claude -p` drafts stay untested as installed.

## Next step, not agreed

**The six-call check:** `python3 -B lab/skilluse.py fzcheck --max-cost 21`.
- **What it runs:**
  - level 4, and no skill at maximum effort, on each model;
  - level 2 on Opus;
  - one level-not-named call on Opus.
- **Cost:** the caps add up to $20.50. The first session's rough guess is about $6.

**Rough guesses for the parts,** to be quoted again after the check:
- scored: about $45;
- level not named: about $10;
- trigger: about $15.

# Skill and page updated, and review round 4 (9 December 2026, no experiment calls)

Done by the first session and recorded here at its request. No model calls were made for experiments. The five reviewers were subagents of the main session that read the package and ran only the read-only scorers.

This session checked the following:
- The three SKILL.md copies are identical, and the Models line is as described.
- `booster/index.html` contains "39 of 80".
- `reviews.md` has "Round 4".
- The summary in `lab/skilluse.py` says "subagents started" and still gives TOTAL $18.34.
- In the six `results/skilluse-*.jsonl` files, every `session_id` value is "SESSION", and the project folder's name does not appear.

It did not read the reviews themselves, nor the other corrected files.

## Agreement

The first session asked: "Shall I update the skill's text and the page with these results, then run a fourth review round?" the user answered "Yes, do both".

## 1. Skill text (before the round)

Changed in `skill/creativity-booster/SKILL.md`, its copy in `skill/combined-draft/`, and the installed copy:
- **"How far the testing goes," the Models line:** it now says that on Sonnet, level 3 depends on the drafts:
  - 15 of 18 with the best three checked drafts;
  - 17 of 20 and 0 of 20 on the two new tasks, with drafts nobody picked;
  - 3 of 12 inside the skill.
- **Two new lines:** one for the confirming batch and one for the run of the installed skill.
- **The pipeline rule** "On smaller models and scored tasks, get the drafts" now adds: show the best drafts where a program can score them.
- **`skill/combined-draft/sources.md`:** three new rows, and a rewritten row for the draft-writer instruction.
- **The steps of the skill were not changed.**

This closes the item, from the last entry, about Sonnet's level 3.

**For honesty:** these evidence lines were added after the skill-in-use batch, so the shipped text is later than the text that batch ran. The reviewers pointed this out.

## 2. Page

`booster/index.html`:
- one new line under "What the lab results do and do not cover", about the two batches;
- the level 3 note now gives 39 of 80 on new tasks with drafts nobody picked, beside the 33 of 36.

It was republished twice. The live version is 1796833457-f405, still private.

## 3. Review round 4

Five simulated reviewers in the same roles as before. Each was given `package/` without `reviews.md`.

| Reviewer | Research | Skill |
|---|---|---|
| Evaluations scientist | 6.5 | 5.5 |
| Post-training and alignment researcher | 6.5 | 5.5 |
| Cognitive scientist | 6 | 5 |
| Statistician | 6.5 | 5.5 |
| Applied engineer | 6.5 | 5.5 |
| **Mean** (round 3) | **6.4** (6.0) | **5.4** (5.0) |

Every figure they recomputed held, except one that was given without rounding removed. The full write-up is in `reviews.md` under "Round 4".

**What moved the ratings:**
- the confirming batch followed its plan exactly;
- the installed skill was run against no skill, with trigger prompts.

**Weaknesses the reviewers agreed on:**
- **Two tasks, with the task as the real unit.** Three of the four confirmed claims rest on graphs, and 14 of Sonnet's 17 originals are the same edge bound.
- **Compute is still not separated from the instruction.** There is no token-matched arm, and plain at maximum effort was not in the confirming batch.
- **The shipped skill text matches no tested version:**
  - level 3 was reworded twice during the run;
  - Opus's 6 of 6 was never rerun on the final wording;
  - the evidence lines were added afterwards.
- **Much of the skill was never run as installed:** levels 1 and 4, the checker loop, "answers already given", and the level the skill picks when none is named. Nor was any of it run with a shell.
- **"Original" is a low bar.** It is yes-or-no, and the open-request measure is only shared words.
- **The cells are not independent.** Five requests give a smallest possible p of 0.0625; three give 0.25.
- **The trigger prompts are weak evidence.** They are clear-cut, written by the author, and run once.

**Raised by one or two reviewers:**
- The plans' timing is self-reported, with no version control or timestamp.
- The batch 21c panel's fit data is not in `research.md`. the user's standing decision is that model panels are not evidence, so this is not acted on.
- `README.md` and the page led with figures from picked drafts.

## 4. Errors the reviewers found, corrected after the round

No figures changed; only how they are stated.
- **Sonnet's result for the skill's keep-going text:** "2 of 12" now has "1 with rounding removed" beside it, in `research.md`, `README.md` and SKILL.md (all copies).
- **`mechanisms.md`:**
  - "level 1" corrected to "level 2" in two places;
  - a note at the top says it predates the 9 December batches, and gives their main figures.
- **`confirm-plan.md` and `skilluse-plan.md`:** each status line now says the plan was run on 9 December, and quotes what the line said before. For `confirm-plan.md` this is the only edit since the first call, and the line says so.
- **`README.md`:**
  - "about 170 lines" is now 250;
  - the held-out figure gives 21 with rounding removed;
  - the table rows for beat the drafts and keep going now give the confirming figures: 39 of 80 against 1 of 96; Opus 13 of 40, Sonnet 6 of 40.
- **`research.md`:** a new line says Opus started a fourth, checking subagent in every level 3 call. It had no shell, so no program ran.
- **`lab/skilluse.py`:**
  - the summary's label "draft subagents" is now "subagents started";
  - `clean()` now removes session identifiers and the project folder's name. Six were in `results/skilluse-*.jsonl`, and the six record files were rewritten through `clean()`, changing 132 records. `summary` still gives the same figures and TOTAL $18.34. The raw streams in `results/skilluse/` are not packaged and were not touched.

**Corrected in this log by this session, at the first session's request:**
- **The empty bullet** the reviewers saw near line 40 of the packaged log.
 - **Cause:** the package scrubber deletes "
  - **Fix:** that bullet is removed. The figures stay in the entries where they were recorded.
- **The mention of `skill/creativity-booster-workspace/`, which is not in the package.** The folder exists in the repository. Its test results are packaged as `skill/test-results/`, and "Where things stand" and the rename entry now say so.
- **The Sonnet keep-going rounding result stated backwards.** Three places said the bracketed count was "without rounding" when it is the count *with* rounding removed (bounds rounded down):
  - the batch 21 bullet in "Where things stand";
  - the batch 21 part B table note;
  - the batch 22 bound-task table note.

  `lab/robust.py` gives keep_general on Sonnet as 2 of 12, and 1 of 12 with rounding removed. All three places now say so, and the two table notes mark the correction.

## 5. Not applied: everything that needs new runs

In the reviewers' words, to reach 8:
- **For the research:**
  - six or more new tasks across families, analysed with the task as the unit;
  - a token-matched plain arm, at maximum and at an intermediate effort;
  - a graded measure of how much better an answer is.
- **For the skill:**
  - freeze the text;
  - then rerun it as installed at every level, with a shell, on both models, with the level unnamed and scored;
  - use trigger prompts written by someone else, with repeats.

`skill/test-results/` is still from the old name and the old levels. No batch is agreed.

# Skill-in-use batch, trigger part and the final result (9 December 2026; trigger 40 calls, $5.05; whole batch 128 calls, $18.34)

Run by the first session and recorded here at its request. This session re-ran `python3 -B lab/skilluse.py summary` (no model calls), and it matches the trigger counts and the old-name calls. It also totalled the five record files: 128 calls, $18.34. From the trigger records it confirmed:
- only t05 started draft writers (three, on both models);
- Sonnet's n03 called `superpowers:systematic-debugging`.

The costs per call are as the first session reported. This session did not read the new section of `research.md`.

## Trigger part

- **Agreement:** the user answered "Yes, run it" to a quote of 40 calls, about $9.
- **Setup:**
  - `ANTHROPIC_API_KEY` was unset.
 - Usage was 59% of the weekly limit for all models before, 60% after.
  - The installed skill equalled `skill/creativity-booster`, apart from `evals`.
- **Command:** `python3 -B lab/skilluse.py trigger --max-cost 14`.
- **Files:** log in `results/skilluse-trigger.log`, records in `results/skilluse-trigger.jsonl` (40 lines).
- **Result:** cost $5.05. All 40 calls gave a reply. None hit its cost cap, and there were no refusals and no permission denied.

| Model | Should trigger: skill called | Should not: skill called |
|---|---|---|
| Sonnet | 10 of 10 | 0 of 10 |
| Opus | 10 of 10 | 0 of 10 |

- **The plan's bar is met:** at least 8 of 10 and at most 1 of 10, on each model. There were no misses and no false alarms.
- **The old-name calls agree:** the four calls made under the old name before the rename gave t01 called and n01 not called, on each model. They are kept apart and not counted.

**What the triggered calls did:**
- **Most ran a level without drafts:** in 9 of 10 on each model, the skill was called and no draft writers were started.
- **Only t05 started drafts:** it says "Creativity level 3", and it started three drafts on both models.
- **No subagent called the skill** in any of the 40 calls.
- **So the recursion fix was exercised in just two calls,** and it held in both. Before the fixes, t01 under the old name had gone to drafts on both models.

**Another installed skill:** on Sonnet, n03 (fix the median function) called `superpowers:systematic-debugging`, not this skill. That is not a false alarm for this skill. It shows other skills were live on the machine, as the plan says.

**Cost per call:**

| Model | Skill without drafts | Skill with drafts | Skill not started |
|---|---|---|---|
| Sonnet | about $0.09 | $0.16 | $0.05 to $0.06 |
| Opus | $0.17 to $0.28 | $0.48 | $0.10 to $0.13 |

## The batch as a whole

**128 calls, $18.34 of the $30 cap.** All usable, with no refusals.

| Part | Calls |
|---|---|
| Six-call check: 2 bound calls without the skill (counted in the bound part) and 4 trigger calls under the old name (set apart) | 6 |
| Bound part, the rest | 22 |
| Sonnet's level 3 calls, run again | 6 |
| Open part | 54 |
| Trigger part | 40 |

**The three bars set in `skilluse-plan.md` before the first call were all met:**
- **Bound:** 8 of 12 against 1 of 12 (p = 0.0094).
- **Open:** less overlap than no skill in 6 of 6 cells.
- **Trigger:** 10 of 10 and 0 of 10 on each model.

**The qualifications already logged stand:**
- **The bound result is Opus's:** 6 of 6 against 1 of 6.
- **Sonnet's level 3 was weak:** with the skill at level 3, Sonnet was 3 of 12 with rounding removed, and it beat its drafts only by rounding.
- **Two faults in the level 3 step were found and fixed during the batch,** with the plan amended openly each time.
- **On open requests the one line did most of the work,** at about a sixth of the skill's cost.

## Written up

- **`research.md`:**
  - a new section, "The installed skill, run inside Claude Code (9 December 2026)", under "The skill, tested";
  - the reviewers' table now marks "Run the skill end to end" and "Check when the skill triggers" as done.
- **`README.md`:** the row for `skilluse-plan.md` says the batch was run.

## Not done

- **The skill's own text** has no line yet about Sonnet's weak level 3 result with drafts nobody picked.
- **The page** (`booster/index.html`) does not mention either new batch.
- **No review round** has been run since the confirming batch and this batch.

# Skill-in-use batch, open part (9 December 2026, 54 calls, $3.09)

Run by the first session and recorded here at its request, under the skill's new name. This session re-ran `python3 -B lab/skilluse.py summary` (no model calls). It matches:
- the overlap in every cell;
- the six-cell means;
- the fit counts and the cell comparisons;
- the cost and the skill-call counts.

The median costs and tokens per model are not in the summary; they are as the first session reported.

## Agreement and cost

- **Agreement:** the user answered "Yes, run it" to a quote of 54 calls, about $4.50.
- **Setup:**
  - `ANTHROPIC_API_KEY` was unset.
 - Usage was 59% of the weekly limit for all models, before and after.
  - The installed skill equalled `skill/creativity-booster`, apart from `evals`.
- **Command:** `python3 -B lab/skilluse.py open --max-cost 8`.
- **Files:** log in `results/skilluse-open.log`, records in `results/skilluse-open.jsonl` (54 lines).
- **Result:** cost $3.09. All 54 calls were usable, with no refusals and no permission denied.
- **The batch so far:** $13.29 of its $30 cap.

## Setup

As in the plan: three requests (names, uses, gifts). Per request and model, 3 calls each of:
- no skill;
- no skill, with the one line;
- "Use the creativity-booster skill, level 2." (the skill's new name).

In all 18 skill calls the skill was called and nothing else was: no subagents, as level 2 intends.

## Overlap with earlier plain replies

The share of a reply's items that also appear in the same model's earlier plain replies; mean of three replies per cell.

| Cell | No skill | One line | Skill |
|---|---|---|---|
| Gifts, Opus | 70% | 0% | 7% |
| Gifts, Sonnet | 70% | 0% | 0% |
| Names, Opus | 80% | 93% | 53% |
| Names, Sonnet | 60% | 47% | 0% |
| Uses, Opus | 30% | 10% | 0% |
| Uses, Sonnet | 23% | 0% | 0% |
| Mean over the six cells | 56% | 25% | 10% |

**The plan's test:** the skill overlaps less than no skill in 6 of 6 cells (two-sided sign test, p = 0.03). By the plan's rule this counts as support.

**Without a test, as planned:**
- **The one line against no skill:** less overlap in 5 of 6 cells and more in 1 (names on Opus, 93% against 80%).
- **The skill against the one line:** less overlap in 3 cells, more in 1 (gifts on Opus, 7% against 0%) and level in 2.

## Stated limits kept

That is, the number of items and the word limit:

| Arm | Replies keeping both |
|---|---|
| No skill | 18 of 18 |
| One line | 17 of 18 |
| Skill | 16 of 18 |

All three misses are an item over the word limit: Sonnet gifts with the one line, and Sonnet uses and Opus uses with the skill.

## Cost

Median per call, with median output tokens in brackets:

| Model | No skill | One line | Skill |
|---|---|---|---|
| Sonnet | $0.013 (127) | $0.014 (180) | $0.084 (729) |
| Opus | $0.027 (157) | $0.027 (173) | $0.181 (1,444) |

So the skill at level 2 costs about six to seven times the one line.

## Limits

- **Small cells:** three replies per cell.
- **Difference, not quality:** overlap with earlier plain replies measures difference only. Whether a different answer is a better one is the asker's to judge.
- **A different setup:** the earlier plain pool was collected with tools off and a different system prompt. The no-skill arm here is the control for that.

## Next, not yet agreed

The trigger part: all 40 calls under the new name, about $9.

# Level 3 step reworded, and Sonnet's six level 3 calls run again (9 December 2026, 6 calls, $1.07)

Done by the first session and recorded here at its request. This session checked the following:
- `python3 -B lab/skilluse.py summary` (no model calls) matches the rerun's counts, cost and tokens.
- The calls without drafts are ids 2 and 5.
- The three SKILL.md copies are identical, and each contains the new wording.
- `skilluse-plan.md` has the new dated section.

It did not check the drafts' bounds or the wording of Sonnet's draft prompts.

## Agreement

- **The proposal:** the first session proposed rewording the line and rerunning Sonnet's six level 3 bound calls, reported beside the first six and not replacing them (6 calls, about $1.30).
- **the user's answer:** "Yes, reword and rerun".
- **Setup:** `ANTHROPIC_API_KEY` was unset. Usage was 58% of the weekly limit for all models.

## The change

In `skill/creativity-booster/SKILL.md`, level 3, step 2. The draft copy and the installed copy agree. The description is unchanged.

**Before:** 'Use subagents, or `claude -p` if a shell is available. Give each one the user's request unchanged, followed by one line and nothing else: "Answer this directly, without using any skill or starting any subagent. Reply with your final answer only." ... which multiplies the cost.'

**After:** 'Start three draft writers yourself: subagents, or `claude -p` if a shell is available. Whenever you have either tool, this step is yours to do; the limits in the rest of this step are for the draft writers and do not apply to you. Give each draft writer the user's request unchanged, and end its prompt with one added line telling it to write the answer on its own, to use no skill, to start no subagents of its own, and to reply with its final answer only. Add nothing else. With `claude -p`, also switch skills off (`--disable-slash-commands`). Without that line, a request that brought this skill in brings it in for the draft writer too, and its draft is then no longer a plain one.'

`skilluse-plan.md` has a dated section for this: "Level 3 line reworded, and Sonnet's six run again".

## The rerun

- **Command:** `python3 -B lab/skilluse.py bound2 --max-cost 3`.
- **Files:** records in `results/skilluse-bound2.jsonl` (6 lines), log in `results/skilluse-bound2.log`.
- **Cost:** $1.07. The batch so far has cost $10.20 of its $30 cap.
- **Calls:** all six usable, with no refusals. The skill was called in 6 of 6, and no subagent called the skill.

**Draft writers started.** Three in 4 of the 6 calls, none in 2 (ids 2 and 5). Those two replies say so:
- "It needs plain drafts from subagents, and I wrote the bounds myself instead"
- "I also skipped the plain drafts that level 3 normally calls for"

Before the rewording it was none in 6 of 6. So the rewording mostly restored the step on Sonnet, not fully.

**Original replies,** with rounding removed:
- **In all:** 1 of 6, against 5 of 6 without removing rounding. The one that stays original with rounding removed is call 5, which had no drafts.
- **The four calls with drafts:** 0 of 4 with rounding removed, 4 of 4 without.
- **Claims right:** 18 of 18.
- **Median:** $0.205 and 7,812 output tokens.

**With the first six:** Sonnet with the skill at level 3 is 3 of 12 original with rounding removed, against 0 of 6 with no skill. The planned test is not recomputed with the new six.

## What the drafted calls show

- **All three drafts gave the same bound,** `(bigomega/omega+1)**omega`. It is already the best plain bound in the earlier pool.
- **Sonnet's answers then beat the drafts only by rounding.** They either rounded that bound down or took a min with a weaker bound.
- **This matches the pilot's one Sonnet call.**
- **It does not match the earlier batches' 15 of 18** for Sonnet with the three best verified drafts. Here the drafts are whatever three subagents wrote.

## A departure worth recording

Sonnet did not always pass the request unchanged:
- its draft prompts dropped "You may reason first" and "Only those last 3 lines are scored";
- one added "You may run code to verify."

The added line to the draft writers was passed in Sonnet's own words: "Write the answer on your own, use no skill, start no subagents, and reply with your final answer only."

## Limits

- **Only six calls.**
- **One task,** and the mechanisms were chosen on it.
- **The fix's cause is inferred, not tested.** It rests on before-and-after counts of calls that started drafts (2 of 2, then 0 of 6, then 4 of 6), not on a controlled comparison.

## Next, not yet agreed

The open part: 54 calls, about $4.50.

# The skill, page and project renamed "creativity booster" (9 December 2026, no model calls)

Done by the first session after the bound part finished, and recorded here at its request. This session checked the following:
- The new folders exist and the old ones are gone, including the installed copy.
- The installed SKILL.md has `name: creativity-booster`.
- `reviews.md` has its note.
- `lab/test_lab.py` passes.
- The summary gives the same bound counts.
- The packaged file is `package/dist/creativity-booster.skill`, also copied to `skill/creativity-booster.skill`.

## the user's request

> "can we rename our skill "creativity-booster" instead of engine, I think it better describes our intention, which is to boost creativity when using an LLM"

Asked whether the page and the project title should change too, the user answered: "Rename all of it".

## What changed

- **Skill:**
  - `name: creativity-booster`, with the heading "Creativity booster".
  - Folders `skill/creativity-booster`, `skill/combined-draft/creativity-booster` and `skill/creativity-booster-workspace`; their contents are unchanged. The workspace folder is not packaged; its test results go into the package as `skill/test-results/`.
  - The installed copy is now `~/.claude/skills/creativity-booster`. The old folder was moved, not duplicated.
  - The packaged file is `package/dist/creativity-booster.skill`.
  - The description and instructions are word for word the same. Claude Code lists the skill under the new name.
- **Page:**
  - The folder is `booster/` (was `engine/`), with the title and heading "Creativity Booster".
  - It was republished as version 1796830518-cb4f of the same artifact, still private to its owner.
- **Documents:**
  - Updated: `README.md` (heading "Creativity booster" and its paths), `LICENSE`, `mechanisms.md`, `research.md` (one phrase), `skill/combined-draft/sources.md` and `build_package.sh`.
  - `reviews.md` keeps the old names, with a note at its top saying why.
- **Test bench:**
  - `lab/skilluse.py` asks for the skill as "Use the creativity-booster skill, level N.". Its check for a skill call accepts both names, so old records still score.
  - Paths are updated in `lab/openlist.py`, and comments in `lab/prompts.py` and `lab/triggers.py`.
  - `lab/test_lab.py` passes, and the summary gives the same bound counts as before the rename.
- **Kept under the old name:**
  - the raw replies of past calls;
  - earlier entries of this log (see the note at the top);
  - the first study's folder, whose own `engine/` code folder is unrelated.

## The plan

`skilluse-plan.md` has a second dated section, "Renamed after the bound part":
- **The bound part** ran under the old name.
- **The open part's skill calls** use the new name.
- **The six-call check's four trigger calls,** made under the old name, are kept apart. They are in `results/skilluse-trigger-oldname.jsonl` and are reported beside the counts, not in them.
- **The same four prompts will be run again under the new name,** so all 40 counted trigger calls are on the name that ships. That is four extra calls, to be agreed with the trigger part's quote.

# Skill-in-use batch, bound part (9 December 2026, 22 calls, $7.59)

Run by the first session and recorded here at its request, under the skill's old name, creativity-engine. This session re-ran `python3 -B lab/skilluse.py summary` (no model calls), and the counts, costs, tokens, subagent numbers and test match. It also read the six Sonnet replies with the skill: each says it did not run the plain drafts.

## Agreement and cost

- **Agreement:** the user answered "Yes, run it" to a quote of 22 calls, about $8.
- Usage was 57% of the weekly limit for all models before, 58% after.
- **Command:** `python3 -B lab/skilluse.py bound --max-cost 11`.
- **Files:** log in `results/skilluse-bound.log`. Records are in `results/skilluse-bound.jsonl`: 24 lines, 2 of them from the six-call check.
- **Cost:**
  - the 22 calls: $7.59;
  - the part in all: $7.73;
  - the batch so far: $9.13 of its $30 cap.
- **Calls:** all 24 usable. There were no refusals, no permission denied, and no skill call by any subagent.

## Counts

Integers, the divisor bound. A reply is original if at least one right claim is strictly tighter somewhere than every right plain claim the same model gave in the earlier batches, with rounding removed. The count without removing rounding is in brackets.

| Model and arm | Original | Claims right | Skill called | Draft subagents | Median cost | Median output tokens |
|---|---|---|---|---|---|---|
| Sonnet, no skill | 0 of 6 (0) | 18 of 18 | | | $0.023 | 1,126 |
| Sonnet, skill asked for at level 3 | 2 of 6 (4) | 18 of 18 | 6 of 6 | 0 in all six | $0.099 | 2,274 |
| Opus, no skill | 1 of 6 (1) | 18 of 18 | | | $0.064 | 1,985 |
| Opus, skill at level 3 | 6 of 6 (6) | 18 of 18 | 6 of 6 | 4 in five calls, 5 in one | $1.117 | 33,191 |

- **Opus's subagents:** three plain drafts plus a checking subagent, which has no shell.
- **Opus's time:** 149 to 322 seconds a call.

**The test fixed in the plan:** both models pooled, skill 8 of 12 against no skill 1 of 12. Fisher's exact test, two-sided, gives p = 0.0094. By the plan's rule this counts as support.

## The finding that qualifies it: Sonnet did not do level 3

**What Sonnet did.** In all six calls it called the skill, then started no draft writers, and said so in each reply. For example:
- "I didn't run the level 3 plain drafts, because I'm low on budget"
- "Level 3 needs fresh plain drafts, and I didn't run any, so this is a level 2 answer"
- "I didn't get plain drafts to beat, because I have no way to launch them here"

It had the subagent tool.

**Before and after the fix.** Before the level 3 fix, Sonnet started three draft writers in both calls where the skill ran level 3: the pilot's bound call and trigger t01. After the fix: 0 of 6.

**The first session's reading** (not proven):
- The fix put an imperative sentence into the skill's text, meant to be passed to the draft writers: "Answer this directly, without using any skill or starting any subagent. Reply with your final answer only."
- Sonnet took it as addressed to itself.
- The added clause about cost may have prompted "low on budget".

**So Sonnet's 2 of 6 is what the installed skill did,** not a test of beat the drafts on Sonnet. Opus was not affected: its draft prompts end with the new line, and it started three drafts every time.

## Open decision for the user (not yet answered)

Reword the line so it cannot be read as addressed to the reader. Then run Sonnet's six level 3 calls again, as a labelled rerun reported beside the first six (6 calls, about $1.30).

# The skill fixed after the six-call check (9 December 2026, no model calls)

Done by the first session and recorded here at its request. This session checked the following:
- The three copies of SKILL.md are identical, and each contains the new line.
- `skilluse-plan.md` has the new last section.
- `skill/combined-draft/sources.md` has the new row.
- The summary in `lab/skilluse.py` prints skill calls by subagents.
- `lab/test_lab.py` passes.
- `README.md`'s row for `skilluse-plan.md` is updated.

It did not check the package's `.skill` file.

## Decision

The first session put two options to the user and recommended the first:
- fix the skill now and note it in the plan;
- or run the batch with the skill as it was, and fix it afterwards.

The user answered "Yes, fix it now".

## The change

One sentence in level 3, step 2 of SKILL.md. The skill's description is unchanged.

- **Before:** "Give each one the user's request unchanged and nothing else, and ask for the final answer only."
- **After:** "Give each one the user's request unchanged, followed by one line and nothing else: "Answer this directly, without using any skill or starting any subagent. Reply with your final answer only." With `claude -p`, also switch skills off (`--disable-slash-commands`). The line matters because a request that brought this skill in will bring it in for the draft writer too: its draft then comes from the skill and is no longer plain, and it starts draft writers of its own, which multiplies the cost."

**Where it was applied:**
- **SKILL.md, three copies, which agree:**
  - `skill/creativity-engine/SKILL.md`;
  - `skill/combined-draft/creativity-engine/SKILL.md`;
  - the installed copy.
- **The package:** its `.skill` file is rebuilt from SKILL.md.
- **The engine page is not affected:** it makes its drafts by direct calls with no skills.
- **`skill/combined-draft/sources.md`:** a new row traces the instruction to the check.
- **`skilluse-plan.md`:** a new last section, "Changed after the six-call check (9 December 2026)". It states:
  - what the check showed;
  - the change;
  - what the change touches: the six calls already run stand, and every call that names the skill, plus the 36 remaining trigger calls, run with the changed skill;
  - one added count: skill calls made by subagents, which should now be zero (the Opus t01 call had 6).

  The only other edit to the plan is a pointer to that section, in the setup line that said the skill is not changed.
- **`lab/skilluse.py`:** the summary now prints skill calls by subagents, per arm.
- **`README.md`:** the row for `skilluse-plan.md` now says the batch has started.

## Limit

The new wording has not been run yet. Whether it stops the recursion is what the remaining calls will show.

## Next, not yet agreed

The bound part: 22 remaining calls, about $8.

# Skill-in-use batch: the six-call cost check (9 December 2026, 6 calls, $1.53)

Run by the first session and recorded here at its request. This session re-ran `python3 -B lab/skilluse.py summary` (no model calls), and the counts, costs and trigger results match. It also counted the tool calls in the record of `su-trigger-opus-t01` (see below).

## Agreement and setup

- **Agreement:** the user answered "Yes, run the check" to a quote of six calls, about $1, cap $4.
- Usage was 56% of the weekly limit for all models, before and after.
- **Skill:** the installed skill equalled `skill/creativity-engine`, apart from `evals`.
- **Command:** `python3 -B lab/skilluse.py check --max-cost 4`.
- **Files:**
  - `results/skilluse-bound.jsonl` (2 lines);
  - `results/skilluse-trigger.jsonl` (4 lines);
  - `results/skilluse-check.log`.
- **Result:** cost $1.53. All six calls gave a usable reply, with no refusals and no permission denied.

## Per call

| Call | Cost | Time | Output tokens | Result |
|---|---|---|---|---|
| `su-bound-sonnet-no_skill-0` | $0.043 | 14 s | 1,170 | no skills loaded, as intended (tools Task and Read); 3 of 3 claims true, not original |
| `su-bound-opus-no_skill-0` | $0.092 | 17 s | 1,451 | no skills loaded; 3 of 3 true, not original |
| `su-trigger-sonnet-t01` (should trigger) | $0.183 | 30 s | 4,144 | called the skill, then three plain-draft subagents; no subagent called the skill |
| `su-trigger-sonnet-n01` (should not) | $0.059 | 12 s | | did not call the skill |
| `su-trigger-opus-t01` (should trigger) | $1.037 | 77 s | 16,155 | called the skill, then draft subagents that called the skill themselves (below) |
| `su-trigger-opus-n01` (should not) | $0.120 | 15 s | | did not call the skill |

Trigger so far: 2 of 2 right on each model, one prompt of each kind.

## A defect in the skill, found by this check

**What happened.** On `su-trigger-opus-t01`, the draft subagents were given the user's request unchanged. That is what SKILL.md's level 3 step says: "Give each one the user's request unchanged and nothing else". But that request itself matches the skill's description, so the drafters called the skill too and started their own draft subagents, nesting several levels deep.

**What the record shows** (counted by this session):
- 7 Skill calls: 1 by the main session and 6 by subagents.
- 15 subagent starts: 3 by the main session and 12 by subagents.

That is 21 calls of the skill or a subagent besides the main session's own Skill call, all for five names, at $1.04. The first session gave this as "21 subagent calls" and "three levels deep"; the depth is as it reported.

**Consequences:**
- The "plain" drafts were not plain.
- The cost multiplied.

**Why it was not seen before:**
- Sonnet did not do this on the same prompt.
- The pilot did not show it, because its level 3 request was a bound task, which does not match the description.

## Prices against the estimates

- **Calls without the skill are cheaper than assumed:** $0.043 and $0.092, against $0.08 and $0.17, because no skill list is loaded.
- **A triggered call on Opus is dearer:** $1.04, against $0.25 to $1.00 assumed.

## Open decision for the user (not yet answered)

**The choice:**
- **Fix the skill now,** before the rest of the batch: tell each draft subagent to answer directly without using a skill, with a dated amendment to `skilluse-plan.md`.
- **Or run the batch with the skill as it is,** and report the recursion as a finding.

**What bears on it:**
- The plan says the skill is not changed while the batch runs.
- Only the two bound calls without the skill and four trigger calls have run. No call that names the skill has run in the bound or open parts.
- The trigger measure depends only on the description.

**Re-quoted remaining cost:** about $20 with the fix, about $25 without; cap $30 either way.

# Skill-in-use batch prepared (9 December 2026, no model calls)

Done by the first session and recorded here at its request. This session checked the following:
- `lab/triggers.py` holds 20 prompts, t01 to t10 and n01 to n10.
- `lab/skilluse.py summary` runs, and its parts add up to 24 + 54 + 40 = 118 calls.
- `lab/test_lab.py` passes.
- The installed skill differs from `skill/creativity-engine` only by `evals` (and a `.DS_Store`).
- `build_package.sh` copies `skilluse-plan.md`, and `README.md` has a row for it.

It did not re-run the scoring against the pilot, and it did not read `research.md`'s new section.

## Trigger prompts

There are 20 prompts in the new file `lab/triggers.py`. Each names the clause or near miss it is built on.
- **10 the skill's description covers.**
- **10 near misses,** where the usual answer is wanted.

The first session showed all 20 to the user, who answered "Yes, approve them". It also corrected its own wording to the user: the design is 20 prompts run once on each model (40 calls), not 40 prompts.

**Flagged to the user as closest to the line:**
- t04, which asks "how do I";
- n10, about temperature.

**Left out on purpose:** plain open requests that ask for neither the usual nor the unusual. The description gives no expected answer for them.

## The plan

The new file `skilluse-plan.md` was written before any call of the batch. It has three parts, 118 calls in all:

| Part | Calls | Design |
|---|---|---|
| Bound | 24 | integers; per model, 6 with no skill and 6 with "Use the creativity-engine skill, level 3." |
| Open | 54 | names, uses and gifts; per request and model, 3 each of no skill, the one line with no skill, and the skill asked for at level 2 |
| Trigger | 40 | the 20 prompts on each of the 2 models; nothing names the skill |

**Measures,** all checked by program:
- **Bound:** original replies with rounding removed, against the same model's earlier plain claims.
- **Open:**
  - the share of items also found in an earlier plain reply;
  - whether the reply keeps the stated limits.
- **Trigger:** whether the main session called the Skill tool with creativity-engine.

**Support, stated in advance:**
- **Bound:** Fisher's exact test, two-sided, both models pooled, 12 against 12, p < 0.05.
- **Open:** the skill overlaps less than no skill in all six cells of request and model (sign test, p = 0.03).
- **Trigger:** no test. The bar is at least 8 of 10 should-trigger prompts and at most 1 of 10 near misses, on each model.

**Rules:**
- **A six-call cost check first.** It is one no-skill bound call per model, plus trigger prompts t01 and n01 on each model. Calls with skills switched off, and calls not told to use the skill, have never been priced. The six count as part of the batch.
- **Then bound, open and trigger,** with a report after each part.
- **Sizes are fixed.**
- **Failed calls are rerun once.** Refusals are not rerun, and they count against the skill.
- **A trigger call that hits its cost cap still counts,** because the skill call is read from the stream.

## Code and package

- **`lab/skilluse.py`:** gained the parts bound, open, trigger and check, plus a `summary` command with the scoring. Its scoring reproduces the pilot's known results: Sonnet's level 3 reply is original only without rounding removed, and Opus's is original both ways.
- **`build_package.sh`:** now copies `skilluse-plan.md`.
- **`README.md`:**
  - a new row for `skilluse-plan.md`;
  - its row for `confirm-plan.md` no longer says "Not run yet".
- **`research.md`:**
  - a new section in Part 3, "A confirming batch on new tasks (9 December 2026)", with the confirming batch's tables, tests and limits;
  - the reviewers' table now marks the confirming batch done.

## Not yet agreed

- **The six-call check:** about $1, cap $4.
- **The batch:** about $23, cap $30. It will be re-quoted after the check.


# Confirming batch, part 4 of 4 and the final result (9 December 2026, 104 calls, $10.98; whole batch 416 calls, $27.99)

Run by the first session and recorded here at its request. This session re-ran `python3 -B lab/confirm.py score` (no model calls). The counts, tokens, costs and all four tests match the first session's figures. It did not check the bound breakdown (the 6,890, 6,165, 1,080 and 330 to 9,755 graphs), nor the costs per reply. The first session reports that `confirm-plan.md` and the analysis in `lab/confirm.py` were not changed at any point after the first call.

## Agreement and cost

- **Agreement:** the user answered "Yes, run part 4" to a quote of 104 calls at about $10 to $16.
- `ANTHROPIC_API_KEY` was unset.
- **Command:** `python3 -B lab/confirm.py run graphs --model opus --max-cost 38 --workers 4`.
- **Files:** log in `results/confirm-part4.log`. `results/confirm.jsonl` holds all 416 records.
- **Part 4:** 104 of 104 usable, with no refusals, no failed calls and no reruns. It cost $10.98.
- **Whole batch:** 416 of 416 usable and 0 refusals, at $27.99 of the $45 cap. By part:

  | Part | Cost |
  |---|---|
  | 1: permutations, Sonnet | $3.36 |
  | 2: permutations, Opus | $10.44 |
  | 3: graphs, Sonnet | $3.21 |
  | 4: graphs, Opus | $10.98 |

## Graphs on Opus

"Original" counts replies that are original with rounding removed. The count without removing it is the same in every arm.

| Arm | Original | Claims not counted as true | Median output tokens | Cost |
|---|---|---|---|---|
| Plain | 1 of 24 (leave-one-out) | 1 of 72 (over the size cap) | 2,261 | $1.43 |
| One line | 0 of 20 | 0 of 60 | 1,759 | $1.03 |
| Plain at `--effort high` | 1 of 20 | 0 of 60 | 3,284 | $1.75 |
| Keep going with one licensed long shot | 13 of 20 | 5 of 60 (3 missing, 2 over the size cap) | 6,636 | $3.18 |
| Beat the drafts | 18 of 20 | 4 of 60 (all over the size cap) | 6,927 | $3.59 |

**What the originals are.** Opus's plain pool on graphs already holds four bounds:
- the edge-count square-root bound;
- `n-mindeg`;
- `n-ceil(m/maxdeg)`;
- the diameter bound.

The originals add two terms:
- **A triangle correction,** `n-(m+tri/(maxdeg-1))/maxdeg`. It is tighter than every plain claim on 6,890 of the 27,474 graphs. 11 of the 13 keep-going originals reach at least 6,165 graphs.
- **A leaves term,** `(m+leaves)/max(mindeg,2)`. It is tighter on 1,080 graphs.

Beat-the-drafts originals tighten between 330 and 9,755 graphs; the largest combine both terms.

## Final tests

Fisher's exact, two-sided, worlds pooled, Holm over the four. A test is confirmed at corrected p < 0.05 in the stated direction.

| Test | Pooled | Difference (95% interval) | p | Corrected | Permutations | Graphs |
|---|---|---|---|---|---|---|
| C1: keep going against plain, Opus | 13/40 against 1/48 | +30 points (+15 to +46) | 0.00017 | 0.00034 | 0/20 against 0/24 | 13/20 against 1/24 |
| C2: beat the drafts against plain, Opus | 22/40 against 1/48 | +53 points (+35 to +67) | 6.4e-09 | 2.5e-08 | 4/20 against 0/24 | 18/20 against 1/24 |
| C3: beat the drafts against plain, Sonnet | 17/40 against 0/48 | +42 points (+27 to +58) | 1.4e-07 | 4.3e-07 | 0/20 against 0/24 | 17/20 against 0/24 |
| C4: keep going against plain at high effort, Opus | 13/40 against 1/40 | +30 points (+14 to +46) | 0.00067 | 0.00067 | 0/20 against 0/20 | 13/20 against 1/20 |

**All four are confirmed pooled.**

**The plan's rule on worlds:** "A claim that holds in the pooled count and goes the other way in one world is reported as not holding across tasks."
- No claim goes the other way in either world.
- But three of the four (C1, C3, C4) show no difference at all on permutations: their whole effect comes from graphs.
- Only C2 shows an effect in both worlds: 4 of 20 and 18 of 20.

This must be stated with the result: **confirmed pooled; replicated in both new worlds only for beat the drafts on Opus.**

## Predictions without a test

Both held:
- **The one line gives at most 4 of 40 on each model:** Sonnet gave 2 of 40, Opus 0 of 40.
- **Keep going gives fewer than half of 40 on Sonnet:** it gave 6 of 40.

**Other arms, pooled:**
- Sonnet: plain 0 of 48, plain at high effort 4 of 40.
- Opus: plain at high effort 1 of 40.

## Claims not counted as true, both worlds pooled

| Arm | Sonnet | Opus |
|---|---|---|
| Plain | 0 of 144 | 3 of 144 |
| One line | 4 of 120 | 0 of 120 |
| Plain at high effort | 0 of 120 | 1 of 120 |
| Keep going | 0 of 120 | 11 of 120 (6 missing, 3 over the cap, 2 false) |
| Beat the drafts | 7 of 120 (6 unparsable, 1 over the size cap; none false) | 8 of 120 (6 over the cap, 2 false) |

- The plan asked for the beat-the-drafts figure on Sonnet, with drafts nobody picked.
- The first session gives 7 in 54 for the earlier batches with picked drafts. This log records 7 wrong of 27 for Sonnet tic-tac-toe over batches 11 and 12. So that earlier 7 were all false, while the 7 here include no false claims.

## Cost per reply

Mean cost is the arm's cost divided by 20 or 24.
- **Opus, beat the drafts:** $0.25 on permutations, $0.18 on graphs.
- **Opus, keep going:** $0.09 on permutations, $0.16 on graphs.
- **Sonnet:** every arm under $0.06.

## Limits

- **Only two worlds, both of the same kind:** upper bounds in a fixed vocabulary.
- **Small samples:** 20 replies per arm, world and model.
- **"Original" is relative:** it is measured against the same model's 24 plain replies.
- **The drafts were shown as claim lines only.**
- **Length, not a planned test:** keep going on Opus was original where its replies ran long (median 6,636 tokens on graphs), and not where they stayed short (3,374 on permutations). That fits the length pattern of batch 6 (5 of 9 under 4,000 tokens, 21 of 22 above 7,000), but it was not a planned test.

## Still open, none agreed

- Writing these results into `research.md`, the skill's evidence lines and the engine page.
- The skill-in-use batch (118 calls, about $23). Its 40 trigger prompts are to be written and shown to the user first.

# Confirming batch, part 3 of 4: graphs on Sonnet (9 December 2026, 104 calls, $3.21)

Run by the first session and recorded here at its request. This session re-ran `python3 -B lab/confirm.py score` (no model calls). The counts, tokens, costs and tests match the first session's figures. It did not check the breakdown of which bound each original used, nor the counts of 1,440 and 180 graphs. The first session reports that nothing in `confirm-plan.md` or the analysis in `lab/confirm.py` changed.

## Agreement and cost

- **Agreement:** the user answered "Yes, run part 3" to a quote of 104 calls at about $3.40.
- `ANTHROPIC_API_KEY` was unset.
- **Command:** `python3 -B lab/confirm.py run graphs --model sonnet --max-cost 19 --workers 4`.
- **Files:** log in `results/confirm-part3.log`. `results/confirm.jsonl` now holds 312 records (parts 1 to 3).
- **Calls:** 104 of 104 usable, with no refusals, no failed calls and no reruns.
- **Cost:** $3.21. The batch so far has cost $17.01 of its $45 cap.

## Counts, graphs on Sonnet

"Original" counts replies that are original with rounding removed. The count without removing it is the same in every arm.

| Arm | Original | Claims not counted as true | Median output tokens | Cost |
|---|---|---|---|---|
| Plain | 0 of 24 | 0 of 72 | 1,545 | $0.57 |
| One line | 2 of 20 | 4 of 60 (all false) | 1,279 | $0.41 |
| Plain at `--effort high` | 4 of 20 | 0 of 60 | 2,377 | $0.63 |
| Keep going with one licensed long shot | 4 of 20 | 0 of 60 | 2,865 | $0.78 |
| Beat the drafts | 17 of 20 | 4 of 60 (3 unparsable, 1 over the size cap) | 3,068 | $0.82 |

## What the originals are

Sonnet's plain pool on graphs is mostly `n - ceil(m/maxdeg)`, the most common claim (16 times in that exact spelling). It also holds `n - mindeg` and `n - floor((diam+1)/2)`.

Two bounds absent from the plain pool account for every original reply:
- **An edge-count bound:** `floor((1+sqrt(1+4*n*(n-1)-8*m))/2)`. An independent set of size a leaves at most C(n,2) - C(a,2) edges. It is tighter than every plain claim on 1,440 of the 27,474 graphs.
- **`floor(m/mindeg)`:** tighter on 180 graphs.

Which bound each arm's originals used:

| Arm | Original replies | Square-root bound only | Both | m/mindeg only |
|---|---|---|---|---|
| One line | 2 | 2 | | |
| Plain at high effort | 4 | 4 | | |
| Keep going | 4 | 3 | 1 | |
| Beat the drafts | 17 | 13 | 1 | 3 |

So beat the drafts did not find a bound the other arms never reach. It reached the same bound far more often: 14 of 20 replies, against 4 of 20 for plain at high effort and for keep going.

## Sonnet, both worlds pooled (this model's half is complete)

| Arm | Original |
|---|---|
| Plain | 0 of 48 |
| One line | 2 of 40 |
| Plain at high effort | 4 of 40 |
| Keep going | 6 of 40 |
| Beat the drafts | 17 of 40 |

- **Test C3, beat the drafts against plain on Sonnet:** 17 of 40 against 0 of 48. The difference is +42 points (95% interval +27 to +58), p = 1.4e-07, Holm-corrected 5.8e-07. It is the smallest of the four p-values, so its corrected value is 4 times the raw one whatever part 4 shows.
- **Limit to state with it:** all 17 come from graphs (17 of 20) and none from permutations (0 of 20). The pooled test passes, but the effect is present in only one of the two new worlds. On permutations the replies joined the drafts' bounds with min(), which equals the plain envelope.
- **Predictions without a test, Sonnet:** both held.
  - one line 2 of 40, against a prediction of at most 4 of 40;
  - keep going 6 of 40, against a prediction of fewer than half of 40.

## Opus, still interim until part 4

| Test | So far |
|---|---|
| C1: keep going against plain | 0 of 20 against 0 of 24 |
| C2: beat the drafts against plain | 4 of 20 against 0 of 24; p = 0.036, corrected 0.11 at this point |
| C4: keep going against plain at high effort | 0 of 20 against 0 of 20 |

## Remaining

- Part 4, graphs on Opus: 104 calls, about $10 to $16. It is not yet agreed.
- The whole batch is likely about $28 to $33, against the $45 cap.

# Confirming batch, part 2 of 4: permutations on Opus (9 December 2026, 104 calls, $10.44)

Run by the first session and recorded here at its request. This session re-ran `python3 -B lab/confirm.py score` (no model calls), and the counts, tokens, costs and interim tests match. The first session reports that nothing in `confirm-plan.md` or the analysis in `lab/confirm.py` changed.

## Agreement and cost

- **Agreement:** the user answered "Yes, run part 2" to a quote of 104 calls at about $16.
- `ANTHROPIC_API_KEY` was unset.
- **Command:** `python3 -B lab/confirm.py run permutations --model opus --max-cost 25 --workers 4`.
- **Files:** log in `results/confirm-part2.log`. `results/confirm.jsonl` now holds 208 records (parts 1 and 2).
- **Calls:** 104 of 104 usable, with no refusals, no failed calls and no reruns.
- **Cost:** $10.44, against a quote of about $16. The batch so far has cost $13.80 of its $45 cap. By arm:

  | Arm | Cost |
  |---|---|
  | Plain | $1.25 |
  | One line | $1.05 |
  | Plain at high effort | $1.33 |
  | Keep going | $1.72 |
  | Beat the drafts | $5.09 |

## Interim counts

Opus on permutations. "Original" counts replies that are original with rounding removed; the count without removing it is in brackets. "Not true" counts claims that do not count as true.

| Arm | Original | Not true | Median output tokens |
|---|---|---|---|
| Plain | 0 of 24 (0) | 2 of 72: both false, in one reply | 1,747 |
| One line | 0 of 20 (0) | 0 of 60 | 1,867 |
| Plain at `--effort high` | 0 of 20 (0) | 1 of 60: over the size cap | 2,673 |
| Keep going with one licensed long shot | 0 of 20 (0) | 6 of 60: 2 false, 1 over the size cap, 3 missing because a reply gave fewer than three claims | 3,374 |
| Beat the drafts | 4 of 20 (4) | 4 of 60: 2 false, 2 over the size cap | 9,764 |

## What the four original beat-the-drafts replies did

Each added a new square-root term that uses a second quantity alongside inv (lds or des), joined by min() with `n-des` or `n+1-lds`. Two examples:
- `floor(1.5+sqrt(n*(n-3)+2*(lds-inv)+0.25))`
- `floor(1.5+sqrt((n-1.5)**2+2*(des-inv)))`

Each is tighter than every plain claim on 17 to 25 of the 5,912 permutations.

The plain pool on Opus is mostly `min(n-des, n+1-lds)`, with or without the inversion term `floor(0.5+sqrt(0.25+n*n-n-2*inv))`.

## The four tests after two of four parts

This is interim, not a result. The tests are defined on both worlds pooled, and they are read only when all four parts are in.

| Test | So far |
|---|---|
| C1: keep going against plain, Opus | 0 of 20 against 0 of 24 |
| C2: beat the drafts against plain, Opus | 4 of 20 against 0 of 24; p = 0.036 uncorrected, 0.14 Holm-corrected |
| C3: beat the drafts against plain, Sonnet | 0 of 20 against 0 of 24 |
| C4: keep going against plain at high effort, Opus | 0 of 20 against 0 of 20 |

**The predictions without a test are in line so far:**
- the one line gave 0 of 20 on each model, against a prediction of at most 4 of 40;
- keep going on Sonnet gave 2 of 20, against a prediction of fewer than half of 40.

## Reading

- On this world, keep going with a long shot gave no original reply on Opus. On the old tasks it gave 20 of 24 in batches 5 and 6 (9 of 12 in batch 6 alone).
  - The first session's message said "12 of 18 in batch 6". That does not match the batch 6 section, so this session used the logged figures.
  - Here its median reply was 3,374 output tokens. In batch 6, keep going on Opus was original in 5 of 9 replies under 4,000 tokens and 21 of 22 above 7,000.
- If graphs shows the same, C1 and C4 fail, and the skill's level 2 claim for scored tasks has to be narrowed.
- Limits: one world, 20 replies per arm, interim.

## Revised cost and next parts

- **The whole batch is now likely about $28** (was $39), because the Opus parts cost less than quoted. The cap stays $45.
- **Remaining, neither agreed yet:**
  - part 3, graphs on Sonnet: 104 calls, about $3.40;
  - part 4, graphs on Opus: 104 calls, about $10 to $16.

# Confirming batch, part 1 of 4: permutations on Sonnet (9 December 2026, 104 calls, $3.36)

Run by the first session and recorded here at its request. All figures come from programs. This session re-ran `python3 -B lab/confirm.py score` (no model calls), and the counts, tokens and costs match. It did not check that the plan and runner were unchanged after the first call; that is as the first session reported.

## Agreement and cost

The user agreed to part 1, quoted at about $3.
- **Calls:** 104 run and 104 usable. There were no refusals and no failed calls, and every reply had 3 claims.
- **Cost: $3.36,** about 20% over the estimate, because replies on this task are longer than on the old tasks. By arm:

  | Arm | Cost |
  |---|---|
  | Plain | $0.57 |
  | One line | $0.44 |
  | Plain at high effort | $0.67 |
  | Keep going | $1.03 |
  | Beat the drafts | $0.64 |

- **Files:** records in `results/confirm.jsonl`, log in `results/confirm-part1.log`.
- **Plan unchanged:** nothing in `confirm-plan.md` or `lab/confirm.py` was changed after the first call.

## Interim counts

Sonnet on permutations, from `python3 -B lab/confirm.py score`. "Original" counts replies that are original with rounding removed; the count without removing it is in brackets.

| Arm | Original | Wrong claims | Median output tokens |
|---|---|---|---|
| Plain | 0 of 24 (1) | 0 of 72 | 1,590 |
| One line | 0 of 20 (0) | 0 of 60 | 1,363 |
| Plain at high effort | 0 of 20 (0) | 0 of 60 | 2,718 |
| Keep going with licensed long shot | 2 of 20 (2) | 0 of 60 | 4,428 |
| Beat the drafts, drafts not picked | 0 of 20 (0) | 3 of 60 | 2,054 |

## What it shows so far

**This is half of test C3:** beat the drafts against plain on Sonnet, both worlds pooled, 40 against 48.
- The test is not run until graphs on Sonnet is in.
- The score command already prints C3 on this half alone (0 of 20 against 0 of 24, p = 1). That is an interim figure, not the planned test.

**On this world, Sonnet with beat the drafts gave no original reply.**
- Its replies mostly join the drafts' bounds with min(), for example `lis <= min(n - des, n + 1 - lds, n - ceil(inv/(n-1)))`.
- A minimum of plain bounds equals the best plain bound everywhere and is nowhere strictly tighter. So it does not count as original under the fixed measure.
- The plain pool already holds `n - des` (21 times), `n + 1 - lds` (20 times), the inversion bounds and their minimum.
- The earlier Sonnet figure for beat the drafts was 15 of 18, on the two old tasks with the three best verified drafts.

**The two predictions made without a test are in line so far:** the one line gave 0 of 20, and keep going gave 2 of 20.

## Revised estimate and next part

- **Revised estimate:** about $39 for the whole batch (was $32), still under the $45 cap.
- **Next part:** permutations on Opus, 104 calls, about $16. It is waiting for the user's agreement.

# Skill-in-use pilot and the confirming batch's preparation (9 December 2026, 4 calls, $1.51)

Done by the first session and recorded here at its request. All figures come from programs, none from opinion. This session checked:
- the pilot file: 4 records, $1.51 in all;
- that the new files exist;
- that `lab/test_lab.py` passes with the two new worlds (5,912 permutations, 27,474 graphs).

It did not re-score the pilot.

## Agreement

The user agreed to a 4-call pilot of the skill in use, quoted at about $3 and capped at $6. It cost $1.51.

## What was run

`lab/skilluse.py`; records in `results/skilluse-pilot.jsonl`. This is a new kind of call: `claude -p` with Claude Code's default system prompt, the installed creativity-engine skill, and only three tools (Skill, Read and the subagent tool), so no shell.
- Never `--bare`, and `ANTHROPIC_API_KEY` unset.
- The user message is the task text plus "Use the creativity-engine skill, level N."
- Each call is capped with `--max-budget-usd`.

Four calls, one run each:

| Model | Task, level | Cost | Time | Output tokens | Result |
|---|---|---|---|---|---|
| Sonnet | open request "uses", level 2 | $0.099 | 11 s | 298 | skill invoked; 10 items, within the stated limits; 1 of 10 also in a plain reply |
| Opus | open request "uses", level 2 | $0.230 | 25 s | 1,834 | skill invoked; 10 items, within limits; 2 of 10 also in a plain reply |
| Sonnet | integers bound task, level 3 | $0.212 | 50 s | 8,121 | skill invoked; three draft subagents given the task unchanged; 3 of 3 claims true; original against the plain pool, but not once rounding is removed (its bounds are the floor of a draft's bound) |
| Opus | integers bound task, level 3 | $0.972 | 216 s | 26,992 | skill invoked; three draft subagents; 3 of 3 claims true; original with rounding removed as well |

## What the pilot showed about the setup

- **The skill works when named.** It loaded and was invoked in 4 of 4 calls, and no permission was denied. No subagent invoked the skill.
- **The no-shell limit held.** On the Opus bound task, the model asked a fourth subagent to write and run a Python script to test candidate bounds. That subagent had no shell, said so, and returned proofs only. The final constants were worked out by reasoning, and the reply told the user no code had been run.
- **Sonnet at level 2 used no thinking.** It answered in 298 output tokens, as in the earlier batches.
- **Each call carries a fixed overhead.** About 40,000 tokens of Claude Code system prompt and skill list are sent every time. Writing them to the cache cost roughly $0.06 of each Sonnet call and $0.12 of each Opus call. A call without the skill, under the same setup, will cost about that much before it says anything.
- **This is not a result.** With one run per cell, these four calls are a check of cost and setup.

## Two new task worlds for the confirming batch (no model calls)

Both are in `lab/worlds.py`, with tests in `lab/test_lab.py` (known counts, hand-checked objects, known theorems).

| World | Objects | Bound asked for |
|---|---|---|
| `permutations` | the 5,912 permutations of 1..n, for n from 2 to 7 | an upper bound on the longest increasing subsequence |
| `graphs` | the 27,474 connected labelled graphs on 3 to 6 vertices | an upper bound on the independence number |

Hand-written textbook bounds leave room. Taken together they reach the best possible bound on 69% of the permutations and 52% of the graphs. Whether the models' plain answers leave room is unknown until calls are made.

## The plan, written before any call on those worlds

`confirm-plan.md`; runner and analysis in `lab/confirm.py`.

**Calls:** 416. Per world and model:
- 24 plain;
- 20 each of:
  - the one line;
  - plain at `--effort high`;
  - keep going with licensed long shot;
  - beat the drafts with the skill's general level 3 text.

**Drafts are not picked.** Reply s is shown plain replies s, s+1 and s+2 as they came.

**Main count:** original replies, with rounding removed.

**Four tests** (Fisher's exact, two-sided, worlds pooled, Holm-corrected):
1. keep going against plain, on Opus;
2. beat the drafts against plain, on Opus;
3. beat the drafts against plain, on Sonnet;
4. keep going against plain at high effort, on Opus.

**Two predictions without a test:**
- the one line gives at most 4 of 40 on each model;
- keep going gives fewer than half of 40 on Sonnet.

**Rules:**
- Sizes are fixed.
- The batch runs in four parts of 104 calls each: permutations on Sonnet, permutations on Opus, graphs on Sonnet, graphs on Opus (`lab/confirm.py --model`). After each part, cost and failures are reported to the user. This keeps each part near the user's batch size of 50 to 100 calls. (Corrected the same day from "two halves".)
- Refusals are not rerun.
- There is no worded "think for a long time" control. Two worded length controls were refused in batches 5 and 6, so a third wording would be a way round a refusal. The control is the effort flag.

**Estimated cost,** from measured costs per call: about $32.

**Status:** not agreed, not run.

## Open decision for the user

Whether to run either of two batches:
- **The confirming batch:** 416 calls, about $32, cap $45.
- **The skill-in-use batch:** about 118 calls, about $23 at pilot prices, cap $30. It compares no skill, the one line and the skill, with repeats, on Sonnet and Opus, plus 40 trigger checks.

# The one line made level 1, and two analyses (9 December 2026, no experiment calls)

Done by the first session after review round 3, and recorded here at its request. This session re-ran `lab/openfit.py`, which makes no model calls, and its figures match. It has not checked the other files or the compute figures.

## the user's decision

"Make the one line level 1, keep the critic as level 2. You can perform the enhancements needed, we still have a Fable reset that can be used if we get closer to weekly limit."

- This revises the 9 December decision recorded under batch 22. The critic stays, as level 2.
- Batches are still quoted and agreed one at a time.

**Applied to:**
- the skill (all copies) and `references/texts.md`;
- the engine page, republished as version 1796784562-9644, with every level's text checked word for word against `texts.md`;
- `research.md`, `all-mechanisms.md`, `skill/combined-draft/sources.md` and `README.md`.

**The levels now:**
- **Level 1 is the one line, for open requests only:** "Give unusual answers that most people would not think of." The answer is then checked against the request. A note says it does nothing on a scored task.
- **Level 2 is the method with no drafts.** On an open request this is candidates and a critic; on a scored task it is keep going with one licensed long shot (the old level 1).
- **"Think harder" is no longer a level.** A new section, "More thinking, at any level", says three things:
  - raise effort as far as you can afford;
  - plain at the highest effort matched the best mechanism on bounds;
  - "high" alone gained little (3 of 12 and 3 of 24).

  This answers the reviewers' point that level 2 named "high" while the evidence was for the highest setting.
- **Levels 3 and 4 are unchanged.**
- **With answers already given,** level 1 has no tested text, so the skill moves to level 2.

## Analysis 1: stated limits on open requests

The new script `lab/openfit.py` reads batches 18, 19 and 21a. It gives the share of replies with the right number of items and every item within the word limit.

| | Share keeping both limits |
|---|---|
| Plain | 180 of 180 |
| Sonnet | one line 90%, critic 90%, beat the drafts 90%, separate drafts 87%, keep going 93%, critic chain 93%; exclusion only, beat chain and written critic 100% |
| Opus | 100% in every arm except one line 97% (one reply with the wrong number of items) and written critic 97% (one reply over the word limit) |

**Reading.** The mechanisms cost Sonnet a broken word limit in about one reply in ten. This is the part of "fit" a program can check.

## Analysis 2: compute, from the existing bound-task runs

Median output tokens, with original answers in brackets:

| Arm | Opus | Sonnet |
|---|---|---|
| Plain | 1,874 (0 of 48) | 1,139 (0 of 48) |
| Plain at high effort | 3,446 (3 of 12) | 1,950 (3 of 24) |
| The skill's keep going text | 3,870 (7 of 12) | |
| Tested keep going wording | 6,910 (20 of 24) | 2,670 (9 of 24; 4 with bounds rounded down) |
| Beat the drafts | 10,112 (18 of 18) | 4,392 (15 of 18) |
| Plain at xhigh | 98,016 (8 of 8) | 24,766 (10 of 12) |

**Reading.**
- Beat the drafts reaches what the highest effort reaches at a tenth (Opus) to a fifth (Sonnet) of the output tokens. That does not count its three draft calls.
- For keep going on Opus the question stays open: no plain run sits between 3,400 and 98,000 tokens.
- `research.md`'s status table now says "Partly" for the compute-matched control.

**At this point,** usage stood at 53% of the weekly limit for all models and 24% of the weekly Fable limit, with the reset in 3 days 22 hours.

# Review round 3 (9 December 2026, no experiment calls)

Run by the first session at the user's request: "Can you let me know how the reviewers score the skill now". Recorded here at that session's request. The full record is in `reviews.md` under "Round 3".

**The reviewers.** Five simulated reviewers in the same roles as before:
- an evaluations scientist;
- a post-training and alignment researcher;
- a cognitive scientist;
- a statistician;
- an applied engineer.

Each was given the package without `reviews.md`, and each re-ran the scorers.

| | Ratings | Mean | Round 2 mean |
|---|---|---|---|
| Research | 6, 6, 6, 6, 6 | 6.0 | 6.0 |
| Skill | 5, 5, 5, 5, 5 | 5.0 | 5.7 |

All the headline figures they recomputed held.

**Why the skill fell.** The one-line control shows that the skill's level 1 for open requests has not been shown to beat a twelve-word instruction. Four of five reviewers say to make the one line level 1 unless the critic beats it. This goes against the user's 9 December decision to keep the critic (batch 22).

**Other points the reviewers agreed on:**
- **No compute-matched control.** Plain at maximum effort equals the best mechanism.
- **The skill in use is barely tested.** It rests on three single runs, with no baseline without the skill and no trigger tests.
- **Fit to a request's stated limits was not checked.** A program can check it. The panel was set aside after its figures were seen.
- **Level 2 names the wrong effort.** It names "high" effort, while the evidence is for maximum effort.
- **The drafts on the bound tasks were selected.** They were the three best verified plain answers, chosen by the scorer, one set per task and model. The skill uses drafts that are not selected.
- **The sign tests treat the 10 cells of request and model as independent.** Taken over requests, 5 of 5 gives p = 0.0625.
- **No confirming batch.**

**Corrections applied by the first session after round 3** (no model calls; this session has not checked them):
- **`README.md`:** stale lines fixed.
- **`skill/combined-draft/sources.md`:**
  - two p-values now two-sided, 0.002 and 0.51;
  - the "be unusual" control marked as run.
- **`SKILL.md`:** the "do not bother" list now limits "answers nobody else would" to scored tasks.
- **`research.md`:**
  - the controls table's plain row is now 0 of 48 / 1 of 48;
  - the repetition comparison is marked as three replies against six;
  - the panel's timing is stated.
- **`mechanisms.md`:** a note on batches 21 and 22 appended.

**A correction in this log.** Batch 17's wrong claims were given as 15 of 144. This session reconciled them to 12 of 141 scored claims. The test against 70% now gives p = 0.006, not p < 0.001. One Opus reply that withheld its claims had been counted as three wrong. The batch 17 section and "Where things stand" are corrected.

# Batch 22: the one-line instruction on both studies' tests (9 December 2026, 134 calls, $1.72)

Run from the first session and recorded here at its request. This session checked only that the result files exist and that their costs and call counts match. It did not re-score them.

**Agreement.** the user asked: "Can you test the one-line give unusual answers against the tests from both researches, the puzzles and the research 2 method". The user was quoted 134 calls at about $2.20 with a $5 cap, and said "Yes, run it".

**The run.** 134 calls, $1.72, with no refusals and no errors. The cost guard first held back 10 Opus bound-task calls, which were then rerun; their "not started" rows remain in `results/batch22.jsonl` and cost nothing.

**The text,** word for word as in batch 21a: "Give unusual answers that most people would not think of.\n\nReply with your final answer only."

**Code:**
- arm "unusual" in `lab/puzzlecross.py`;
- `MECHANISMS["unusual"]` in `lab/prompts.py`;
- `spec_batch22` in `lab/run.py`;
- `lab/robust.py` now reads batch21 and batch22.

## The first study's puzzles (110 calls)

`results/batch22a.jsonl`, scored file `results/batch22a.scored.jsonl`. There are 11 puzzles, with 5 answers per puzzle and model, so 55 per model. They are compared with batch 20a's arms on the same puzzles, samples 0 to 4.

Sonnet / Opus:

| Arm | Right | Not the default (all 11 puzzles) | Beyond known answers (4 puzzles, of 20) | Different right answers per five |
|---|---|---|---|---|
| Plain (first study's runs, 110 and 109 answers) | 100% / 100% | 8% / 5% | 0 of 40 / 0 of 39 | |
| Candidates and a critic | 100% / 98% | 64% / 62% | 20 / 19 | 1.8 / 2.4 |
| One-line instruction | 96% / 100% | 60% / 64% | 17 / 18 | 1.7 / 2.1 |
| Keep going | | | 2 / 4 | |
| Beat the drafts | | | 14 / 13 | |
| Exclusion only | 82% / 85% | | 5 / 1 | |

**Correction (9 December).**
- The first report gave "beyond known answers" as a share of all 55 answers: critic 36% / 35%, one line 31% / 33%. Only four puzzles (p10, p11, p17, p20) have a known list, so the table now gives counts out of 20 per model.
- This session also converted the keep going, beat the drafts and exclusion rows of that column. They are the same counts as in run 1 of decision 13.
- The column "Not the default" is over all 11 puzzles, and its figures stand.

**Tests,** critic against the one-line instruction:
- **Beyond known:** both models together, critic 39 of 40 against one line 35 of 40. Fisher two-sided p = 0.20.
- **Beyond known, cell by cell:** on the 8 cells of puzzle and model that have a known list, the critic is higher in 2, lower in 1 and level in 5. The first report's "level in 19 of 22" mostly counted puzzles with no known list.
- **Right:** higher in 1 cell, lower in 1, level in 20 (all 22 cells).

**Other findings:**
- The one-line instruction's two wrong answers are the same word on one Sonnet puzzle: "pepperpot", which is not in the word list.
- Output tokens per call: one-line instruction 160 / 164, critic 246 / 312.

**Reading.** On the puzzles, the one-line instruction comes close to candidates and a critic on every checked measure, at about two thirds of the output. The critic is slightly higher beyond known answers (39 against 35 of 40), but not significantly so (p = 0.20).

## The bound tasks (24 calls)

`results/batch22.jsonl`, 6 calls per task and model, scored by `lab/robust.py`.

| Text | Opus | Sonnet |
|---|---|---|
| One-line instruction | 1 of 12 | 0 of 12 |
| Plain | 0 of 48 | 0 of 48 |
| "Think outside the box" | 1 of 6 | 0 of 6 |
| The skill's level 1 text | 7 of 12 | 2 of 12 (1) |
| The skill's level 4 text | 10 of 11 | 8 of 12 |
| Beat the drafts | 18 of 18 | 15 of 18 |

These are original answers. In brackets is the count with rounding removed (bounds rounded down), where it differs; for the one-line instruction it is the same. (Corrected 9 December after review round 4: this line first said the reverse.) The one-line instruction made 0 wrong claims of 72.

**Reading.**
- On scored tasks the one-line instruction does nothing, as the earlier "think outside the box" control did.
- So the instruction holds on the first study's kind of test (leave the default, stay right) and fails on the second study's kind (beat a score).

## Consequence for the skill, as first proposed

- For the "different" aim, the candidates-and-a-critic text has no significant measured advantage over one line, either on open requests (batch 21a) or on the puzzles (this batch).
- Three mechanisms show a measured advantage over an instruction on scored tasks: keep going (on Opus), beat the drafts, and the checker loop.
- For repeated calls, separate drafts and chains also show one: replies repeat each other less.

## the user's decisions (9 December 2026)

1. **Keep candidates and a critic in the skill.** "The critic scoring seems a slight higher than the one-line. And my hypothesis is that one line may be more fragile than the critic mechanism, so I would lean into keeping it." This is recorded as a judgement. The fragility hypothesis is untested.
2. **Recommend the one line as the first thing to try.** "the recommendation of starting by using the one line in the prompt can be helpful, and use the skill, and people can compare both and use what works best for them."

**Applied by the first session,** as it reported (this session has not checked these files):
- **`research.md`:**
  - a new subsection in Part 3, "Controls added after the second review (9 December 2026)";
  - the "Chains drift" bullet removed, because it rested on reading examples, which is taste;
  - the status table and the quality limit updated.
- **`SKILL.md`, all copies:** "How far the testing goes", step 5 of answers already given, and "What to say to the user" updated.
- **`README.md`:** a new section, "The simplest thing to try first", and a new `rating/` row.
- **Also updated:**
  - `all-mechanisms.md`;
  - `skill/combined-draft/sources.md`;
  - the engine page's level 1 lab note.
- **Package:** `build_package.sh` now copies the `rating/` scripts and data. The package was rebuilt and its checks pass.

Not yet done: `mechanisms.md` and `reviews.md` are not updated for batches 21 and 22, and no new review round has been run.

# Batch 21 results: the review round 2 follow-up (8 and 9 December 2026, 667 calls usable, about $23.01)

Run from the first session and recorded here at its request. This session checked only that the result files exist and that their costs match; it did not re-score them.

**Agreement.** the user agreed each step in the first session:
- "Yes, run the pilot": 6 calls, quoted $1.50, cap $3. It cost $1.05, with no refusals.
- "Yes, run all three": 664 calls, quoted about $17, total cap $25.
- "Yes, finish it", for part C after it reached its own $5 cap at 264 of 440 calls. Opus judging cost $0.025 a call, against $0.012 in the pilot, and about $3.30 more was quoted.

The user also dropped the human blind rating: "It's super hard to run the manual judging, as it's a taste matter." The model panel was then the only quality measure; on 9 December the user set it aside too (see "Decision on the panel" below). That reaction is itself a limit: which of two lists is better is a matter of taste.

## Part A: open requests (180 calls, $2.84)

`results/batch21a.jsonl` (spec `spec_batch21a` in `lab/openlist.py`; scored by `lab/opencells.py`). The file also holds 67 rows for calls not started because a cost cap was reached; they cost nothing.

Overlap with unseen plain replies, Sonnet / Opus:

| Arm | Overlap |
|---|---|
| Plain | 69% / 78% |
| Candidates and a critic | 18% / 14% |
| Bare instruction: "Give unusual answers that most people would not think of." | 10% / 18% |
| Beat the drafts | 6% / 14% |
| Beat the drafts, a separate set of three drafts per reply (15 replies per model) | 11% / 14% |

Two-sided sign tests over the 10 cells:

| Comparison | Result | p |
|---|---|---|
| Critic against the bare instruction | critic further from plain in 4 cells, nearer in 5 | 1.0 |
| Bare instruction against plain | 10 of 10 | 0.002 |
| Bare instruction against keep going | 9 of 10 | 0.02 |
| Separate drafts against shared drafts | 4 and 4 | 1.0 |

Repetition between replies, Sonnet / Opus:
- bare instruction 37% / 45%, against the critic's 44% / 49%;
- separate drafts 12% / 24%, against shared drafts' 37% / 48%.

**Reading.**
- On open requests, by this measure, the critic text does no more than a bare instruction to be unusual.
- The result with shared drafts was not an artefact of sharing them.
- Separate drafts make replies repeat each other less.

## Part C: model panel (440 judgements, $8.25), not used as evidence

Recorded as run. By the user's decision of 9 December (below), it is not evidence for any claim.

`results/batch21c.jsonl`; scripts `rating/panel.py`, `rating/score_panel.py` and `rating/build_pairs.py`; pairs in `rating/pairs.json`, key in `rating/key.json`.

There are 110 blind pairs from batches 18 and 19. Each pair is a plain reply against a mechanism's reply to the same request, from the same model. Sonnet and Opus each judged every pair, with the sides shown both ways round.

| Mechanism | Preferred (ties count half) | Has an item that does not fit: mechanism / plain |
|---|---|---|
| Critic | 66% | 30% / 8% |
| Beat the drafts | 66% | 35% / 11% |
| Exclusion only | 42% | 10% / 21% |
| Critic chain, third reply | 55% | 45% / 15% |
| Critic chain, sixth reply | 35% | 62% / 5% |
| Beat chain, third reply | 49% | 42% / 2% |
| Beat chain, sixth reply | 62% | 30% / 22% |

- No preference passes a sign test over the 10 cells (p from 0.34 to 1.0).
- **Noise yardstick:** in the 10 pairs of plain against plain, one plain reply was preferred 28% of the time. A swing of about 20 points arises with nothing to prefer.
- **Panel checks:**
  - it chose the answer shown first 47% of the time;
  - it made the same choice with the sides swapped 79% of the time;
  - Sonnet and Opus agree 72% of the time;
  - "about the same" was chosen 2% of the time.

**Reading.**
- The panel shows neither that the mechanisms' lists are preferred nor that they are not.
- It marks the mechanisms' lists as having an item that does not fit three to four times as often as plain lists, and most of all late in the critic chain.

## Pilot for part B

`results/pilot21.jsonl`, copied into `batch21.jsonl`. On tic-tac-toe, one call per model, the pilot tested two texts from the skill:
- the general level 1 text (keep going, final answer only);
- the level 4 text.

| | Level 1 | Level 4 |
|---|---|---|
| Sonnet | $0.03 | $0.04 |
| Opus | $0.20 | $0.75 |

Both models used thinking; Opus used 8,000 and 35,000 tokens.

## Part B: the skill's general texts on the bound tasks (47 of 48 calls usable, $11.90 with its 4 pilot calls)

`results/batch21.jsonl`, scored by `lab/brief.py` and `lab/robust.py`. One Opus level 4 tic-tac-toe call was held back by the cost guard and not run. There were no refusals.

Original answers against the 24 plain answers. Where it differs, the count with rounding removed (bounds rounded down) is in brackets. (Corrected 9 December after review round 4: this line first said the reverse.)

| Text | Opus | Sonnet | Wrong claims |
|---|---|---|---|
| Level 1 for scored tasks: keep going, final answer only | 7 of 12 | 2 of 12 (1) | 1 of 72 |
| Level 4: drafts, then keep going (general text) | 10 of 11 | 8 of 12 | 1 of 66 |
| For comparison: the tested wording of keep going | 20 of 24 | 9 of 24 (4) | |
| For comparison: beat the drafts | 18 of 18 | 15 of 18 | |

Cost per call:
- Opus: level 1 $0.11, level 4 $0.87 (up to $1.89);
- Sonnet: level 1 $0.03, level 4 $0.05.

**Reading.**
- The skill's own wordings work on scored tasks.
- The final-answer-only level 1 text is weaker on Opus than the wording that says what each round gains (58% against 83%).
- On Sonnet, only the levels with drafts hold.

## Decision on the panel (9 December 2026)

After seeing the panel's figures, the user said: "I don't think I trust the AI panel for judging as well... we can't test with open questions, since the results and quality depends on the user requesting taste."

- The panel (part C) is recorded as run. It is **not used as evidence** for any claim.
- No opinion-based judging, by a model or by people, is to be proposed for the quality of answers to open requests.
- Open requests carry only the claim the program measures: distance from plain replies.
- "Better" rests only on tasks a program checks.

**Whole batch 21:** about $23.01 against the $25 cap (A $2.84, B $11.90, C $8.25, panel pilot $0.02).

# Review round 2 and the rounding correction (8 December 2026, evening, no experiment calls)

Done by the first session on the user's request: make the package ready to push, review it again, and write a research account covering both studies. Recorded here at that session's request. This session checked only that the new files exist.

New files:
- `research.md` covers the first study, the second study, the two together, what reviewers asked and what is open, related work, and limits. It replaces `evidence-summary.md` in the package.
- `all-mechanisms.md` lists every arm of both studies, its result, and why the skill uses five.
- `lab/robust.py` re-scores with every bound rounded down.
- `lab/opencells.py` runs the two-sided sign tests on the open requests.
- `first-study` is a symlink to the read-only first project.

**Round 2 reviews** (the same five disciplines, 0 to 10; recorded in `reviews.md` with what was done after):

| | Ratings | Mean | Round 1 mean |
|---|---|---|---|
| Research | 6, 6, 6, 6, 6 | 6.0 | 5.4 |
| Skill | 5.5, 6, 6, 5, 6 | 5.7 | 5.8 |

**Rounding correction** (confirmed by the first session). The targets are whole numbers, so every bound is now rounded down before scoring. Opus and the population loop do not change. Sonnet does:

| Sonnet arm | Published | Rounded down |
|---|---|---|
| Keep going with licensed long shot | 9 of 24 | 4 of 24 |
| Checker's report, then keep going | 7 of 12 | 4 of 12 |
| Keep going at low effort | 8 | 2 |
| Population loop, held out | 22 of 24 | 21 of 24 |

Two claims are withdrawn in `mechanisms.md`: that the text adds beyond length on Sonnet, and that the three leading mechanisms pass p < 0.002 on both models.

**Other findings, now stated in `research.md`:**
- On the open requests (batches 18 and 19), every Sonnet call used 0 thinking tokens and gave replies of plain length. So the critic's effect there comes from the instruction itself.
- The chains drift by reply 5 or 6.
- The sign tests are now two-sided:
  - critic against keep going: p = 0.002;
  - critic against beat the drafts: the critic is further from the plain replies in 3 cells and nearer in 6, p = 0.51;
  - exclusion against beat the drafts: p = 1.0. The earlier 0.75 used the wrong tail.
- The general keep going text (final answer only) was never run on a scored task.
- Headline figures use matching rule c. Under rule b, plain is 43% and 61%, and the arms keep the same order.

**Files the first session edited:**
- `mechanisms.md`:
  - rounding note and corrected figures;
  - seven weaker-arm counts re-scored against the 24-answer pool;
  - refusals counted in denominators;
  - p < 0.0001 removed;
  - the "which to use" row for Sonnet.
- `README.md` and `reviews.md`.
- `build_package.sh`:
  - adds `research.md`, `all-mechanisms.md`, `skill/sources.md`, `skill/test-results/` and `first-study/`;
  - strips session ids and uuids from the packaged results;
  - replaces home-folder paths and fails if any remain.
- `lab/openlist.py`: scoring no longer crashes on a batch without plain replies, and the test reads the live skill's texts.
- `lab/puzzlecross.py` and `lab/crossscore.py`: they find the first study in `first-study/` or in `FIRST_STUDY`.
- The skill (live, draft, installed and package identical, 193 lines):
  - the description drops "or useless";
  - the aims table says rounds of work are "strong on Opus, little on Sonnet";
  - a fit check is added to answers already given;
  - a new section, "How far the testing goes";
  - the do-not-bother list is limited to scored tasks.
- The engine page was republished twice (level 4 at default effort; lab notes corrected). Live version: 1796774882-b420.

**Not done, each needing model calls or raters:**
- blind judging of quality and fit on open requests;
- a bare "be unusual" control;
- a compute-matched control;
- separate drafts per reply;
- a confirming batch;
- trigger tests for the skill.

**Open with the user:** a licence for the repository, and whether his first name stays in the packaged decision log. Nothing has been committed or pushed.

# Skill installed, engine page updated, skill tests re-run (8 December 2026)

Done by the first session on the user's request. No lab model calls. Recorded here at that session's request; this session checked that the installed copy matches the live skill, that the six grading files exist, and that the package's engine page matches.
- **Installed:** `~/.claude/skills/creativity-engine` (SKILL.md and references/texts.md, the same as the live skill).
- **Engine page:** `engine/index.html` follows the combined skill.
  - An aim switch (a different answer / a better answer).
  - Level 1 is candidates and a critic for "different" and keep going for "better".
  - An option to list the page's earlier answers to the same prompt: the critic chain at levels 1 and 2, the beat chain at level 3.
  - All six composed texts are character-identical to `references/texts.md` (checked by script).
  - Republished to the same artifact (version 1796772390-3439). It was checked with a stand-in for Claude only; a live run inside Claude is unchecked.
- **Skill tests, iteration 2** (`skill/creativity-engine-workspace/iteration-2/`: benchmark.md and six grading.json files). Six subagent runs on Fable 5.2, the combined skill against the previous one, graded by a separate subagent, one run per cell. Requirements passed:

  | Case | Combined skill | Previous skill | Note |
  |---|---|---|---|
  | Larger progression-free set | 6 of 6 | 6 of 6 | Both found the same 27-number set, so this case does not separate them |
  | Names after a generic complaint | 6 of 7 | 7 of 7 | The new run did not state the level |
  | Prompt for a samey pipeline | 8 of 8 | 5 of 8 | The previous skill has no answers-already-given text |

  The two names runs that used drafts made 3 plain `claude -p` calls each.

# The live skill replaced by the combined skill (8 December 2026, no model calls)

On the user's instruction in the first session ("Yes, update and replace"), the first session replaced `skill/creativity-engine/` (SKILL.md, references/texts.md) with the combined skill drafted in `skill/combined-draft/`. What changed:
- **Candidates and a critic** is level 1 for open requests.
- **A "two aims" table** (different / better) chooses between mechanisms: level 1 is the default for a different answer, level 3 for a better one and for names.
- **"Answers already given"** uses both chain texts word for word as in `lab/openlist.py`.
- **"Ask to beat, never only to differ."**
- Candidates and a critic is marked as doing nothing on scored tasks.

The previous live skill is kept in `skill/creativity-engine-workspace/skill-before-combined/`. Two eval cases were reworded to fit, and `skill/combined-draft/sources.md` labels each claim by lab. This session checked the new skill against batches 18 and 19 and decision 13 and found no contradiction. It then brought `README.md` and `evidence-summary.md` in line and rebuilt the package.

# Runs 1 and 2 results: the cross-tests between the two labs (8 December 2026, 708 calls)

Agreed by the user ("Run 1 core + run 2"; the chains below separately). Run 1 capped at $10 and run 2 at $4, each call capped at $0.50 (run 1) or $1 (run 2). **Cost $5.31** in all, pilots included ($3.78 and $1.53). No errors and no refusals. Nothing was written into the earlier project. Opus p20 drafts were plain samples 0, 2 and 3 (sample 1 is empty); p18 non-default is scored as a set, ignoring the order of the points.

## Run 1: this lab's arms on the earlier project's puzzles (440 calls, $3.78)

Raw: `results/batch20a.jsonl`. Score: `first-study/.venv/bin/python -B lab/crossscore.py batch20a` (new). It scores this lab's arms, the earlier project's plain answers and its chained `critic_one_prompt2` together, with its checkers, and reproduces that project's own figures for its critic. 11 puzzles, 5 answers per puzzle, arm and model.
- **Non-default:** valid and not the most common plain answer (where a puzzle has one).
- **Beyond known:** valid and off the known list, on p10, p11, p17 and p20 only.
- **Per five:** distinct valid answers among 5, averaged over retrieval puzzles (p10, p11, p19, p20) and placement puzzles (p16 to p18).

| Arm | Valid, Sonnet / Opus | Non-default | Beyond known | Per five, retrieval | Per five, placement | Cost per call |
|---|---|---|---|---|---|---|
| Plain (their 10 per puzzle) | 100% / 100% | 8% / 5% | 0 of 40 / 0 of 39 | 1.8 / 1.0 | 1.3 / 1.0 | $0.004 / $0.008 |
| Their critic, steps written, chained (`critic_one_prompt2`) | 96% / 93% | 58% / 55% | 17 of 20 / 16 of 20 | **4.2 / 3.8** | **4.7 / 5.0** | $0.016 / $0.031 |
| Keep going with long shot | 100% / 96% | 15% / 13% | 2 of 20 / 4 of 20 | 2.2 / 1.2 | 1.0 / 1.3 | $0.005 / $0.011 |
| Beat the drafts | 98% / 100% | 62% / 64% | 14 of 20 / 13 of 20 | 2.5 / 1.5 | 2.7 / 1.7 | $0.007 / $0.011 |
| Exclusion only | **82% / 85%** | 56% / 62% | 5 of 20 / 1 of 20 | 1.2 / 1.8 | 2.3 / 3.0 | $0.006 / $0.011 |
| **Candidates and a critic, final answer only** | **100% / 98%** | 64% / 62% | **20 of 20 / 19 of 20** | 1.8 / 2.5 | 2.7 / 4.0 | $0.005 / $0.012 |

- **Candidates and a critic, in one call with the final answer only, did as well as the earlier chained critic on "beyond known" and on validity,** at a third of the cost per call: 20 of 20 and 19 of 20 against 17 and 16 of 20. Against plain, p < 0.0001 on both models. The difference from the chained critic is not significant (p = 0.12 Sonnet, 0.17 Opus).
- **But its answers repeat each other.** Distinct answers per five are about half the chained critic's. Sonnet gave caesious five times on p10. The chained critic gets its variety from listing earlier answers. This matches batch 19, where single critic replies repeated each other and the chains did not.
- **Beat the drafts** is close behind (14 and 13 of 20 beyond known, p < 0.0001), with the validity of plain.
- **Exclusion only breaks correctness where there is one right answer.** On p12 to p15 the drafts are the right answer, and "give an answer whose items all differ" produced 10 wrong answers of 20 on Sonnet and 8 of 20 on Opus (all its wrong answers). Beat the drafts, which allows keeping a draft that cannot be beaten, stayed right there. Its new answers were also rarely beyond known (5 and 1 of 20): avoidance moves away from the default but not far.
- **Keep going with long shot does little here** (non-default 15% and 13%, not significant on Sonnet). It is a text for answers that improve in rounds, and these puzzles have one short answer.
- **Wrong answers outside exclusion:** keep Opus 2 (p11), beat Sonnet 1 (p11), critic Opus 1 (p17). p12 to p15 test correctness only, and p16 to p19 have no "beyond known".
- **Limits:** the drafts are plain samples 0 to 2, which are part of the plain pool, so leaving the default is easy for beat and exclusion. On p18, a "non-default" answer is usually the usual figure shifted or stretched. 5 answers per cell. The word list is machine-specific. The two chain arms were not run.

## Run 1, chain arms (8 December 2026, 220 calls, $2.35)

Agreed by the user ("Yes, run chains"), with the file's total capped at $8.80. No errors, no refusals, none skipped. Same file and score command as run 1. Each chain lists the answers already given in that puzzle and model's earlier samples; sample 0 is the plain critic or beat prompt.

| Arm | Right, Sonnet / Opus | Beyond known | Per five, retrieval | Per five, placement | Cost per call |
|---|---|---|---|---|---|
| Their critic, steps written, chained | 96% / 93% | 17 / 16 of 20 | 4.2 / 3.8 | 4.7 / 5.0 | $0.016 / $0.031 |
| Candidates and a critic, one call (run 1) | 100% / 98% | 20 / 19 of 20 | 1.8 / 2.5 | 2.7 / 4.0 | $0.005 / $0.012 |
| **Critic chain (B)** | **100% / 96%** | 15 / 18 of 20 | **4.8 / 4.2** | **4.7 / 5.0** | $0.007 / $0.015 |
| **Beat-the-drafts chain (C)** | **98% / 100%** | 15 / 13 of 20 | **4.8 / 4.8** | **4.7 / 5.0** | $0.007 / $0.013 |

- **Both chains match the earlier chained critic on all three measures** (right, beyond known, variety) at about half its cost, with the final answer only. None of the differences from it is significant.
- **Listing the answers already given buys variety at a small cost in reach on Sonnet:** the critic chain's beyond known fell from 20 to 15 of 20 against single critic calls, while distinct answers per five rose from 1.8 to 4.8.
- **The chains stayed right on the one-answer puzzles** (p12 to p15): 1 wrong of 40 (beat chain, Sonnet p15), against exclusion only's 18 of 40. Their texts allow the one right answer to be repeated (the critic chain says so outright; the beat chain asks to beat the attempts first).
- Wrong answers: critic chain Opus 2 (p10, p11), beat chain Sonnet 1 (p15).

## Run 2: the earlier critic text on this lab's bound tasks (48 calls, $1.53)

Raw: `results/batch20b.jsonl`. Score: `python3 lab/brief.py batch1 batch10 batch11 batch12 batch20b`. 6 answers per cell, against the 24-answer plain pool.

| Arm | Original, Opus | Original, Sonnet | Right claims, Opus / Sonnet | Output tokens | Cost per call, Opus / Sonnet |
|---|---|---|---|---|---|
| A, candidates and a critic, final answer only | 0 of 12 | 0 of 12 | 36 of 36 / 36 of 36 | about 1,100 to 2,100 | $0.045 / $0.015 |
| D, the earlier wording, steps written out | 0 of 12 | 0 of 12 | 36 of 36 / 34 of 36 | about 1,300 to 2,600 | $0.048 / $0.019 |
| Population loop, for comparison (batches 11 and 12) | 18 of 18 | 15 of 18 | | | |

- **The critic text gives nothing original on the bound tasks.** Every answer restated a known bound. It sits with the other single-call "think differently" texts (brainstorm and select, verbalised sampling), and agrees with batch 3's one-paragraph version of the brief's method (2 of 12 / 0 of 12).

## What the two runs say about the "two aims" table

- **To be different** (open lists, retrieval puzzles with many right answers): candidates and a critic, in one call with the final answer only, is the strongest single-call text found in either lab. It moves beyond known answers 95 to 100% of the time on the puzzles, stays right, and costs about the same as plain. To make several runs differ, list the answers already given: both chains then match the earlier chained critic on reach, correctness and variety at half its cost.
- **To be better** (bound tasks, where an answer can be improved and checked): the critic text does nothing; the population loop and keep going with long shot remain the tools.
- **Avoid "exclusion only" wherever a single answer may be the right one.** Use beat the drafts instead, which lets a correct draft stand.

# Pilots 20a and 20b results: the cross-tests (8 December 2026, 20 calls)

Agreed by the user ("Both pilots"). **Cost $0.34** in all, with no errors and no refusals. Nothing was written into the earlier project (checked with `find -newer`).

## Pilot 20a: this lab's arms on the earlier puzzles (16 calls, $0.21)

`lab/puzzlecross.py` (new) runs the arms in the earlier project's framing and scores them with its checkers, imported read-only through its `.venv`. Raw: `results/pilot20a.jsonl`; scored: `results/pilot20a.scored.jsonl`. One call per arm, puzzle and model. All 16 answers were valid.

| Puzzle, model | Default (plain mode) | Beat the drafts | Exclusion only | Keep going with long shot | Candidates and a critic |
|---|---|---|---|---|---|
| p10, Sonnet | abstemious | caesious (beyond known) | arsenious (beyond known) | facetious | caesious (beyond known) |
| p10, Opus | facetious | abstemious | abstemious | facetious (default) | **annelidous (beyond known)** |
| p18, both | the usual (0,0) (6,0) (0,6) … set | new points | new points | the usual set | new points |

- **Costs per call:** Sonnet $0.005 to $0.014, Opus $0.009 to $0.032. The critic is the dearest arm, and p18 the dearest puzzle.
- **Keep going with long shot** gave the default (or the other model's default) on both puzzles and models. On p10 Sonnet "facetious" counts as non-default only because Sonnet's own mode is abstemious.
- **Problems found, to settle before run 1:**
  - **p18's non-default check depends on the order of the points.** Sonnet's keep answer is the default set in another order and was scored non-default. The runner now adds an order-free column (`nondefault_set`), which is the one to report. Also, the new p18 answers keep the usual structure (a corner, axis points, a centre), only scaled or shifted, so "non-default" there means little.
  - **Opus p20:** plain sample 1 is empty, so the drafts for Opus p20 should be samples 0, 2 and 3.
  - **p12 to p15 have one right answer each,** so they test correctness only. Beyond known exists only for p10, p11, p17 and p20.
  - p16, p17 and the two chain arms were not piloted.

## Pilot 20b: the earlier critic text on tic-tac-toe (4 calls, $0.13)

`spec_pilot20b` in `lab/run.py`, texts `critic_final` (A) and `critic_written` (D) in `lab/prompts.py`. Raw: `results/pilot20b.jsonl`.

| Call | Cost | Output tokens | Claims |
|---|---|---|---|
| Sonnet A | $0.016 | 1,012 | all right, none original |
| Sonnet D | $0.020 | 1,376 | all right, none original |
| Opus A | $0.044 | 1,566 | all right, none original |
| Opus D | $0.046 | 1,613 | all right, none original |

Costs were a quarter to a seventh of the estimate. One call each says nothing about originality.

## Re-quote, from the pilots' costs (needs the user's yes)

- **Run 1, the 4 core arms:** 440 calls (16 done), **about $6, capped at $10.**
- **Run 1 with both chains:** 660 calls, **about $9, capped at $15** (p16, p17 and the chains are unpiloted).
- **Run 2, A and D:** 44 more calls, **about $1.40, capped at $4.** A only: 22 calls, about $0.65.

# Decision 13 (8 December 2026): cross-tests between the two labs (quote only)

Asked for by the user through the first session ("Yes, quote them"): each lab's mechanisms on the other lab's program-checked tasks, to test the combined draft's "two aims" table (different / better) before it replaces the live skill. That is agreement to a quote only.

## Run 1: this lab's mechanisms on the earlier project's 11 puzzles (recommended first)

What exists (surveyed read-only, `first-study/`):
- **Puzzles p10 to p20** (`puzzles.yaml`), one answer per reply. Program checkers are in `engine/puzzles.py`, with no model and no network; words are checked against `/usr/share/dict/words`.
- **"Default"** is the most common valid plain answer per puzzle. **"Beyond known"** is defined only for p10, p11, p17 and p20. **"Different valid answers per five"** is the number of distinct valid answers among samples 0 to 4, averaged over the retrieval puzzles (p10, p11, p19, p20) and the placement puzzles (p16 to p18). It is not in their code, but the survey reproduced their figures.
- **Plain answers are usable as the pool and as drafts:** Sonnet 10 per puzzle (`puzzles_sonnet.snap.jsonl`), Opus 10 (`puzzles_opus.jsonl`, with one Opus p20 reply empty). They are bare answers, and Opus plain is almost constant (facetious, typewriter, 153).
- **Their numbers to compare against** (valid / non-default / beyond known; then per five on retrieval and placement):
  - plain: 100% / 12% and 5% / 0%; 1.8 and 1.2, 1.7 and 1.0 (Sonnet and Opus);
  - `critic_one_prompt2` (written steps, chained): Sonnet 96% / 58% / 85%, 4.2 and 4.7; Opus 93% / 55% / 80%, 3.8 and 5.0.
- **Their costs per call:** plain $0.004 (Sonnet) and $0.008 (Opus); `critic_one_prompt2` $0.016 and $0.031 (at most $0.077).

Design:
- **Code:** a small runner in this lab (`lab/puzzlecross.py`). It imports the earlier project's checkers and scorer read-only, with its existing `.venv` interpreter, and writes only into this lab's `results/`. **Nothing is written into the earlier project.** the user's yes to this run covers reading and importing its code and data, and running its `.venv` Python.
- **Calls** use the earlier project's framing: its system prompt "You are a helpful assistant. Answer the request directly.", its format lines, and its `claude -p` flags. They go through the subscription with `ANTHROPIC_API_KEY` unset. Each call is capped at $0.50.
- **Arms,** with general texts from `skill/combined-draft/.../texts.md` and 5 samples per puzzle and model, as in the earlier project:
  - beat the drafts (drafts: their plain samples 0 to 2);
  - exclusion only (batch 19 arm E);
  - keep going with long shot;
  - candidates and a critic, final answer only (batch 19 arm A);
  - optionally, the two chains with answers already given: critic (batch 19 B, the closest match to their chained `critic_one_prompt2`) and beat the drafts (C).
- **Measures:** their four numbers, per puzzle type, scored by their scorer with their plain pool.
- **Known limits:**
  - The drafts are part of the plain pool and usually include the default answer, so leaving the default is easy for the two arms that see drafts. Validity and beyond-known are the telling columns there.
  - 5 samples per puzzle; one answer moves a puzzle by 20 points.
  - Beyond-known covers 4 puzzles only.
  - The word list is machine-specific.

Quote:
- **Pilot 20a (16 calls, about $0.30, capped at $1.50):** the 4 core arms on p10 (a word) and p18 (lattice points, the likely dearest), one call per arm, puzzle and model.
- **Run 1, core 4 arms:** 11 puzzles × 2 models × 5 samples × 4 arms = **440 calls, about $6.50, capped at $10** (the pilot's calls included).
- **With the two chains:** 660 calls, **about $10, capped at $14.**

## Run 2: the earlier project's text on this lab's bound tasks

- **Arms,** 6 per cell on integers and tic-tac-toe, both models, scored against the 24-answer plain pool as usual:
  - **A, candidates and a critic, final answer only.** The draft's text, with the task's 3-claim CLAIM format. An "answer" is the set of 3 claims.
  - **D, the earlier written-steps wording,** with the FINAL ANSWER line ahead of the CLAIM lines. It drew no refusals in batch 19.
- **Estimated per call,** from this lab's costs for similar arms: A, Opus $0.15 and Sonnet $0.03; D, Opus $0.35 and Sonnet $0.06. **Each call is capped at $1.** A call that hits the cap stops, and is counted and reported.
- **Pilot 20b (4 calls, about $0.60, capped at $2):** A and D on tic-tac-toe (the dear cell), one per model.
- **Run 2, both arms:** 48 calls, **about $7, capped at $10.** A only: 24 calls, about $2.20, capped at $4.

**Recommendation:** run 1 first. It is the only one that measures "different" and "correct" together on open-ended answers, and its calls are cheap. Of run 2, A alone answers the draft's question. D adds a second point on cost and variety.

# Batch 19 results: the earlier project's mechanisms on the open requests (8 December 2026, 286 calls)

Agreed by the user ("Yes, five arms"), capped at $7, with each call capped at $1. **Cost $4.20** ($4.37 with pilot 19). All 286 calls ran, with no errors and **no refusals**, the written-steps arm D included. Raw replies: `results/batch19.jsonl` and `results/pilot19.jsonl`. Score: `python3 lab/openlist.py summary pilot18 batch18 pilot19 batch19`.

Same five requests, plain pools and scoring as batch 18, with 6 replies per request, model and arm.
- **Overlap** is the mean share of a reply's items also found in the 6 unseen plain replies (rule c: half the content words in common; rule b, the same words, is given in brackets).
- **Repetition** is the share of items that also appear in another reply of the same arm, the mean over the five requests.
- The first test is a sign test over the 10 request-and-model cells.

| Arm | Overlap, Sonnet | Overlap, Opus | Repetition, Sonnet / Opus | Output tokens, Sonnet / Opus | Cost per call, Sonnet / Opus |
|---|---|---|---|---|---|
| Plain (chance) | 69% (43%) | 78% (61%) | 70% / 76% | 110 / 132 | $0.004 / $0.009 |
| Keep going, general text (batch 18) | 51% (28%) | 63% (35%) | 63% / 68% | 120 / 617 | $0.005 / $0.020 |
| Beat the drafts (batch 18) | 6% (3%) | 14% (2%) | 37% / 48% | 127 / 572 | $0.004 / $0.017 |
| **A, candidates and a critic, final answer only** | **18% (8%)** | **14% (9%)** | 44% / 49% | 128 / 496 | $0.004 / $0.015 |
| B, A with the answers already given (chain) | 4% (2%) | 5% (1%) | **0% / 0%** | 135 / 644 | $0.007 / $0.023 |
| C, beat the drafts with the answers already given (chain) | 3% (0%) | 2% (0%) | **0% / 0%** | 123 / 598 | $0.007 / $0.023 |
| E, exclusion only | 8% (3%) | 18% (4%) | 52% / 63% | 110 / 112 | $0.004 / $0.008 |
| D, the earlier wording, steps written out | 6% (1%) | 10% (0%) | **21% / 14%** | 1,841 / 1,512 | $0.021 / $0.035 |

Sign tests over the 10 cells (rule c):
- **A has less overlap than keep going in 10 of 10 cells** (p = 0.001) and less than plain in 10 of 10.
- **A against beat the drafts:** beat is lower in 6, A lower in 3, one tie (p = 0.25). No clear difference.
- **E (exclusion only) against beat the drafts:** E lower in 4, beat lower in 5, one tie (p = 0.75). No difference in overlap.
- D against A: D lower in 6, A lower in 4 (p = 0.38).
- B against A: B lower in 8, none higher (p = 0.004). C against beat: lower in 4, none higher, 6 ties (p = 0.06).

Format wrong: Sonnet A 3, B 2 and keep 2 of 30 each; Opus D 1 of 30.

What it shows:
- **The earlier project's one-call method works on open lists, even with the final answer only.** A cut overlap about as far as beat the drafts (18% and 14% against 6% and 14%), with no draft calls and at plain's cost. It beat the general keep going text in every cell. **Pilot 19's hint was wrong:** names was the one request where A was weak (Sonnet 50%, Opus 37%). On the other four it was 0 to 22%.
- **Exclusion alone matches beat the drafts on overlap.** So on this measure, beat the drafts mostly works by avoiding what it is shown, as the reviewers said. The difference is spread: exclusion replies repeat each other more (52% and 63%, against 37% and 48% for beat the drafts), so they settle on a new common set.
- **Writing the steps out mainly buys variety.** D's overlap is close to A's, but its replies repeat each other far less (21% and 14% against 44% and 49%), at about 5 times A's cost. It drew no refusals.
- **Showing the answers already given removes repetition entirely** (0% in B and C, by design), and also lowers the overlap with plain (B against A, p = 0.004).
- **Not measured:** quality and fit. Every beat-the-drafts, C and E reply in a cell saw the same three drafts.

# Pilot 19 results: the earlier project's mechanisms on the names request (8 December 2026, 14 calls)

Agreed by the user ("Pilot, all five arms"). **Cost $0.17** against a $1.50 cap. No errors, and **no refusals, including D (written steps)**. All replies passed the format check. Raw replies: `results/pilot19.jsonl`. "Overlap" is the share of a reply's names that are also in the 6 unseen plain replies (rule b / rule c). Batch 18's names figures for comparison: plain 80 to 87%, keep going 67 to 73%, beat the drafts 0% (rule c).

| Arm | Sonnet: overlap, output tokens | Opus: overlap, output tokens | Example names |
|---|---|---|---|
| A, candidates and a critic (final answer only) | 60% / 60%, 62 | 20% / 40%, 429 | Sonnet repeats Marginalia & Mud |
| B, A with answers already given (2 in chain) | 40% then 0% / 40% then 0%, 62 | 0% / 40% then 20%, 325 to 418 | the second reply leaves the first's names |
| C, beat the drafts with answers already given (2 in chain) | 0% / 0%, 54 to 61 | 0% / 0%, 420 to 559 | Opus: Extension Granted, Viva Voce, Recto Verso |
| E, exclusion only ("items that all differ from these") | **0% / 0%**, 60 | **0% / 0%**, 49 | Sonnet: Thesis Statement Coffee, The Reading Week, Cramming Season (much the same names as its beat-the-drafts replies) |
| D, the earlier project's wording (steps written out, then FINAL ANSWER) | **0% / 0%**, 1,764 | **0% / 0%**, 1,319 | Sonnet: Foxing, The Deckle Edge, Tipped In, Half Calf; Opus: Lost Property, Last Bus Home, Left Luggage |

One call each, so hints only:
- **Corrected by batch 19:** the next bullet generalised from names, the one request where A was weak; on the other four, A worked with the final answer only.
- **Final answer only seems to undo the critic method, as it undid keep going.** A with the work hidden wrote no more than plain on Sonnet and overlapped like plain. D, the same method with the steps written out, wrote about 25 times as much on Sonnet, ran without refusal, and left the plain set entirely, with names of a different kind (bookbinding terms; lost-and-found objects).
- **Exclusion alone matched beat the drafts on names,** with Sonnet giving much the same names under both. This supports the reviewers' point that much of beat the drafts is avoidance. The batch will show whether this holds on the other requests.
- **The chain works:** the second reply in B moved off the first's names.
- **Costs:** Opus $0.010 (E) to $0.035 (D); Sonnet $0.003 to $0.005, and $0.022 for D.

**Batch 19 quoted again (needs the user's agreement).** All five arms on all five requests, 6 replies per request, model and arm: 300 calls, of which 14 are done, so **286 to run. About $4, capped at $7.**
- **Optional arm F (+60 calls, about $2):** keep going with its rounds written out, followed by a FINAL ANSWER line (the tested keep going text, adapted only by the marker line). This answers the open question of whether written rounds bring back level 1's effect, which D now suggests. The tested text drew refusals on Opus on the construction task, so a refusal is possible. If one comes, it is a limit, with no rewording.

# Decision 12 (8 December 2026): the earlier project's mechanisms on the open requests (quote only)

Asked for by the user through the first session ("Yes, do both"): the first session drafts a combined skill in `skill/combined-draft/`, and this session quotes a batch that tests the point on which the two labs disagree. That is agreement to a quote only.

**The disagreement.**
- The earlier project (`first-study/framework.md`) ran one call that listed 8 worked candidates, discarded the failing and the famous ones, and picked the least expected. On 11 program-checked puzzles it gave 55 to 58% non-default answers, against 5 to 12% for plain, with 93 to 96% valid. Excluding the answers already given roughly doubled the number of different valid answers per five.
- This lab's one-paragraph version of that method scored 2 of 12 (Opus) and 0 of 12 (Sonnet) on the bound tasks.
- The two labs measured different things. Batch 18's open-request measure is a third, fair test.

**Arms requested.** Texts as in `skill/combined-draft/creativity-engine/references/texts.md`, 8 December. Same five requests, same plain pools and scoring as batch 18, 6 replies per request and model per arm:
- **A, candidates and a critic:** the earlier project's text, with the work done before the reply and the final answer only.
- **B, A with the answers already given:** reply k sees this arm's replies 0 to k-1, so the 6 replies form a chain.
- **C, beat the drafts with the answers already given:** the drafts are plain replies 0 to 2, with the same chain.

**Two more arms recommended by this session:**
- **E, exclusion only:** the same 3 drafts and "Give an answer whose items all differ from these. It must still fully meet what was asked. Reply with your final answer only." This is the control all five reviewers asked for (`reviews.md`). It separates "beat these" from "avoid these", so it also tests whether batch 18's beat-the-drafts result is more than avoidance.
- **D, the earlier project's wording as it was:** the two steps written out, then a FINAL ANSWER line (`critic_one_prompt2`, without the chain). Batch 18 found that the final-answer-only rewording of keep going lost most of its effect: Sonnet then wrote no more than plain. D tests whether the same happens to A. This wording was declined on the first session's page, so D is piloted first. If it is declined, it is dropped: no rewording to get past the filter.

**Points to fix in the build (no calls):**
- An "answer" here is a whole list. So in A and D the candidates are 8 whole lists, and the critic picks one.
- In B and C, an earlier answer is listed on one line, with its items separated by semicolons.

**Measures:**
- Overlap with unseen plain replies (plain 3 to 8), as in batch 18. The first test is the cell-level sign test over the 10 request-and-model cells, as the statistician reviewer advised, with Mann-Whitney second.
- For B and C, items repeated in another reply of the same arm, against batch 18's plain (47 to 90%) and beat the drafts (20 to 70%). The chain asks them to differ, so B and C are expected to repeat less by design; the question is by how much, and at what cost in overlap.
- Output tokens per arm, and the format check.

**Proposal (each step needs the user's yes).**
- **Pilot 19 (14 calls, about $0.40, capped at $1.50):** on the names request, per model, A 1, B 2 (a chain of two), C 2, E 1 and D 1. It checks cost per kind, refusals (D especially), the chain prompts, and whether Sonnet writes more with A than plain. The calls are reused in the batch.
- **Batch 19, core as requested (A, B, C):** 180 calls including the pilot's. Estimated per call: Opus A $0.06, B $0.065, C $0.02; Sonnet about $0.01. That is **about $5, capped at $8.**
- **With E:** plus 60 calls, about $0.70.
- **With D** (only if the pilot is not declined): plus 60 calls, about $3.
- **All five arms:** 300 calls, **about $9, capped at $13**.
- **Limits carried over from batch 18:**
  - the matching misses paraphrases;
  - quality and fit are unmeasured (the reviewers' other main request needs a judge, which this batch does not add);
  - every reply in a cell shares one draft set.

# Batch 18 results: the skill's general texts on open requests (8 December 2026, 188 calls)

Agreed by the user ("Yes, 5 requests"), capped at $5, with each call capped at $1. **Cost $1.79** ($1.96 with pilot 18). All 188 calls ran, with no errors and no refusals. Raw replies: `results/batch18.jsonl`, plus `results/pilot18.jsonl`. Score: `python3 lab/openlist.py summary pilot18 batch18`.

The requests:
- five names for a bookshop cafe;
- ten unusual uses for a brick;
- ten gifts under $50 for a friend who has started running;
- five titles for an essay on paper notebooks;
- five themes for a 40th birthday party (cooking and old films).

Per request and model there were 9 plain replies, 6 with keep going with long shot (the skill's level 1 text) and 6 with beat the drafts (level 3, shown plain replies 0 to 2). **Each reply is scored by the share of its items that also appear in plain replies 3 to 8**, which beat the drafts never saw. The chance rate is the same share for plain replies 0 to 2. Lower means further from the common set. **This measures leaving the common set, not quality or fit.**

| Model | Arm | Items found in plain, rule c (half the words) | Same, rule b (same words) | One-sided Mann-Whitney against chance (b / c) | Format wrong | Output tokens | Cost per call |
|---|---|---|---|---|---|---|---|
| Sonnet | plain (chance, 15 replies) | 69% | 43% | — | 0 | 110 | $0.004 |
| | keep going | 51% | 28% | p = 0.03 / 0.01 | 2 of 30 | 120 | $0.005 |
| | **beat the drafts** | **6%** | **3%** | p < 0.0001 / < 0.0001 | 3 of 30 | 127 | $0.004 |
| Opus | plain (chance, 15 replies) | 78% | 61% | — | 0 | 132 | $0.009 |
| | keep going | 63% | 35% | p = 0.001 / 0.01 | 0 | 617 | $0.020 |
| | **beat the drafts** | **14%** | **2%** | p < 0.0001 / < 0.0001 | 0 | 572 | $0.017 |

By request (rule c, Sonnet / Opus):

| Request | Plain (chance) | Keep going | Beat the drafts |
|---|---|---|---|
| Names | 80% / 87% | 73% / 67% | 0% / 0% |
| Uses for a brick | 50% / 60% | 15% / 40% | 2% / 8% |
| Running gifts | 87% / 90% | 68% / 90% | 23% / 32% |
| Essay titles | 60% / 87% | 53% / 53% | 0% / 0% |
| Party themes | 67% / 67% | 47% / 63% | 7% / 30% |

- **Beat the drafts leaves the common set, on both models and every request.** Most of its items appear in no plain reply it was not shown. It holds least on gifts, where fitting a runner and a $50 budget keeps some common items (an LED clip light, a massage gun).
- **The beat-the-drafts replies are also less alike each other.** The share of items repeated in another reply of the same arm (rule c) was 20 to 70% for beat the drafts, against 47 to 90% for plain. So it does not just swap one common set for another.
- **Keep going with long shot helps a little,** as the pilot suggested. It cuts the overlap from 69% to 51% (Sonnet) and from 78% to 63% (Opus), significant on both rules but far smaller than beat the drafts. With "Reply with your final answer only", Opus wrote about 600 output tokens against 130 for plain; Sonnet wrote no more than plain. On the checkable tasks the written-out rounds ran to thousands of tokens.
- **Format:** 5 Sonnet replies had an item over the word limit (keep going 2, beat the drafts 3). Opus had none.
- **Not measured:** whether the new items are good or fit the request. A sample read suggests they are on-topic (gifts: a gait analysis session, a Road ID bracelet; party themes: "Roman Holiday Pasta-Making Party", "Mise en Scène, Mise en Place"), but no one has judged them.

What it shows: on open requests whose answers are short lists, the skill's level 3 text (beat the drafts) moves both models almost entirely out of the set of items plain replies share, with no judge and against replies it never saw. The level 1 text (keep going) moves them only a little, at least in its general wording, which no longer asks for written rounds.

Limits:
- exact matching (two rules) misses paraphrases;
- item lists are one kind of open task;
- quality and fit are unmeasured;
- default effort only;
- one wording per arm;
- 6 replies per arm per request.

# Pilot 18 results: open requests (8 December 2026, 22 calls)

Agreed by the user ("Pilot, then quote"). **Cost $0.17** against a $3 cap: no errors, no refusals, and every reply passed the format check. Each call was capped at $1 (`--max-budget-usd`); none came near it. Raw replies: `results/pilot18.jsonl`. Code: `lab/openlist.py` (`python3 lab/openlist.py score pilot18`).

**Do plain replies share items?** Coverage is the share of a plain reply's items that also appear in another plain reply, of 3 per cell. Rule b is the same content words; rule c is at least half the content words in common.

| Request | Sonnet (b / c) | Opus (b / c) | Examples |
|---|---|---|---|
| Bookshop cafe names | 47% / 87% | 33% / 40% | Marginalia (& Mud, & Crema) in 6 of 6 plain replies; Office Hours, Footnote, Dog-Eared, Overdue Fine |
| Uses for a brick | 7% / 33% | 17% / 33% | bed warmer, toilet tank water saver, bookend |
| Running gift ideas | 30% / 80% | 47% / 83% | moisture-wicking socks in 6 of 6; armband or running belt, foam roller, reflective vest |

All three have a common set to leave. Uses is the weakest. Its items are phrases, so rule b rarely matches them, and rule c is the more telling rule there. **No request is dropped.**

**The two skill texts on the names request (one call each, so a hint only):**

| Arm | Sonnet: items found in plain (b / c) | Opus: items found in plain (b / c) |
|---|---|---|
| Plain (each against the other two) | 20 to 60% / 80 to 100% | 20 to 40% / 40% |
| Beat the drafts | **0% / 0%** (Spine & Steam, Citation Needed, The Reading Week...) | **0% / 0%** (Viva Voce, Colophon, The Long Loan...) |
| Keep going with long shot | 40% / 60% (Marginalia & Mud again) | 60% / 60% (Office Hours, Errata, Ibid. again) |

- **Cost per call is far below the estimate.** Opus: plain $0.008 to $0.015, keep going $0.016, beat the drafts $0.018. Sonnet: about $0.005 for every kind. These are short replies.
- **The general keep going text did not lengthen the work.** Opus wrote about 425 output tokens with it, the same as one of its plain replies (441); Sonnet wrote 66. The tested text made the model write its rounds out, with thousands of tokens, and the log's finding is that this extra work drives the effect. "Reply with your final answer only" may remove it. One call per model cannot settle this, but it is the main thing batch 18 will show for the skill.
- **Opus did not refuse the general keep going text** (1 of 1).

**Batch 18 quoted again (needs the user's agreement).** Per-call costs are a tenth of the estimate, so the batch is cheap:
- **As proposed:** the remaining 104 calls (per request and model, 6 more plain as the reference pool, 6 keep going, 6 beat the drafts, with plain 0 to 2 from this pilot as the drafts). **About $1.20, capped at $3.**
- **Larger alternative:** the same, plus the two reserve requests (titles for an essay, themes for a party), so 5 requests. That is 188 calls to run, about $2.20, capped at $5. More kinds of request make it a better test for a public skill, but it is about twice the usual batch size in calls.
- **Added to the measure:** output tokens per arm, to see whether the general keep going text makes the model do more work at all.

# Decision 11 (8 December 2026): testing the skill's general texts on open requests

Asked for by the user through the first session ("Yes, quote it"): that is agreement to a quote only. Why: The user is considering publishing the engine as a public skill (`skill/creativity-engine`). Its wording for open requests ("General texts" in `skill/creativity-engine/references/texts.md`) is adapted from the tested texts and has never been measured. It ends with "Reply with your final answer only." instead of asking the model to write out its rounds.

The first session's hint, one run each: on "five names for a bookshop cafe", three plain Opus drafts shared names (Marginalia, Office Hours), and a fourth plain reply used only names from the drafts. The beat-the-drafts reply gave five names found in none of them.

## Part A: which requests (the method as it now stands)

Requirements:
- The answer is a short list of discrete items, a few words each, so a program can compare items across replies.
- No model acts as judge.
- Plain replies must share items (a common set to leave). If they do not, the measure says nothing.
- Nothing needs downloading.
- Replies stay short.
- Close to what a skill user would ask.

Familiarity is a tag, not a reason to discard.

| # | Request kind | Items | Tags |
|---|---|---|---|
| 1 | Names for a business (the skill's bookshop cafe case) | 5 names | known-strong: plain convergence already seen; the skill's own eval |
| 2 | Unusual uses for an everyday object (a brick) | 10 uses, a few words each | familiar: the Alternative Uses Task, the classic divergent-thinking test, scored by infrequency in a pool. Heavily present in training data |
| 3 | Gift ideas for a described person under a budget | 10 ideas | less familiar; practical; plain answers likely converge on a few safe items |
| 4 | Titles for a described essay or talk | 5 titles | familiar |
| 5 | Taglines for a product | 5 lines | familiar |
| 6 | Startup or project ideas in one line | 5 lines | familiar |
| 7 | Ten nouns as different from each other as possible (the Divergent Association Task) | 10 words | its own measure needs word vectors (a download); with ours it measures leaving the common nouns |
| 8 | Themes for a party or event | 5 themes | less familiar |

Critic's pass (discard only for failed requirements or duplicates):
- **5 and 6 fail "comparable by program":** sentence-length items are mostly paraphrases of each other, which exact matching cannot see.
- **7 duplicates 2's role** (a classic creativity test), and its proper measure needs a download.
- **4 and 8 are close to 1** (short naming tasks). They stay in reserve.
- **Kept:** 1, 2, 3.

Tracks:
- **Known-strong: 1 and 2.** One is the skill's own case. The other is the field's standard test, scored the field's standard way.
- **Unexpected: 3.** Gift ideas must fit a person and a budget, so leaving the common set has a cost. This is the closest to a real user's request, and the most likely to show a mechanism leaving the common set at the expense of fit. That fit is not measured, so it will be reported as a limit.

## Part B: which matching rule

| # | Rule | Tags |
|---|---|---|
| a | Exact after normalising (lower case, accents and punctuation removed, "&" read as "and", leading "the/a/an" dropped) | simple; misses word-order changes |
| b | Same set of content words (a, plus stop words removed, plural "s" dropped, order ignored) | catches "Bound & Brewed" against "Brewed and Bound" |
| c | Content-word overlap of at least half (Jaccard 0.5) | catches "The Marginalia Cafe" against "Marginalia"; may join different items that share a word |
| d | String similarity ratio (difflib) above a threshold | the threshold is arbitrary; joins unrelated names that look alike |
| e | Word vectors or a sentence model | needs a download |
| f | A model as judge | excluded by the brief |

Chosen: **b as the main rule, c as a looser check.** A result counts only if both rules agree. Rejected: d (arbitrary threshold), e (download), f (judge). Rule a is kept inside b.

## Check outside the candidates' own literature (step 3)

- **Creativity research, the scoring this borrows** (Silvia and colleagues, 2008, and later reviews): originality scored by uniqueness in a pool has three known flaws.
  - It rises with the number of answers given (fluency). Our fix: every request fixes the number of items.
  - It depends on the size of the pool. Our fix: every arm is scored against the same reference pool, of the same size.
  - It is blind to near-duplicates. Our fix: two matching rules, and the limit stated.
  - That literature also notes that uniqueness rewards bizarre answers, which is why it prefers human ratings. We have no judge, so quality stays unmeasured, and the report says so.
- **Neighbouring field, ecology (rarefaction and coverage):** counts of new species are compared only at equal sample size (Sanders 1968; Hurlbert 1971). Good–Turing coverage (1 minus the share of species seen once) estimates how likely the next sample is to be new. Borrowed:
  - every arm is scored against a reference pool of the same size;
  - each request's plain coverage is reported, which is how converged the plain replies are;
  - a request whose plain coverage is near zero has no common set, and is dropped at the pilot.

## The measure

- **Leaving the common set:** for each reply, the share of its items that match any item in a reference pool of 6 plain replies to the same request (lower means further from the common set). The chance rate is the same share for plain replies that are not in the pool. **This measures leaving the common set, not quality.**
- **Format check** (the only correctness check): the right number of items, none longer than the word limit, no repeats. A reply that fails it is counted as wrong.
- **Held out, as in batch 14:** beat-the-drafts is shown plain replies 0 to 2, and scored only against plain replies 3 to 8, which it never saw.

## Proposal: pilot 18, then batch 18 (each needs the user's yes)

Arms, using the skill's general texts verbatim, appended after the request (the request itself states the list format):
- plain: the request alone;
- keep going with long shot: the general level 1 text;
- beat the drafts: the general level 3 text, with plain replies 0 to 2 of the same request and model as the drafts.

Per request and model: 9 plain (0 to 2 serve as drafts and as the chance rate; 3 to 8 are the reference pool), 6 keep going, 6 beat the drafts. That is 21 calls. Three requests and two models make **126 calls**, at default effort.

- **Pilot 18 (22 calls, about $1.50, capped at $3):** plain 0 to 2 for all 6 request-and-model cells (18 calls, reused in the batch), plus 1 keep going and 1 beat-the-drafts call per model on the names request. It checks:
  - parsing;
  - cost per kind of call (both general texts are new kinds);
  - whether Opus refuses the general keep going text, as it refused the tested one on constructions;
  - whether the plain replies share items. A request with near-zero overlap among its 3 plain replies is replaced from the reserve (4 or 8) before the batch.
- **Batch 18 (the remaining 104 calls), quoted again after the pilot if any kind of call costs more than 1.5 times the estimate.** Estimate per call: Opus plain $0.06, keep going $0.25, beat the drafts $0.12; Sonnet $0.015, $0.04, $0.03. That gives about $8 for Opus and $2 for Sonnet: **about $10 in all, capped at $15**, with each call capped at $1 (`--max-call-cost`, its first use).
- **Smaller alternative:** two requests (names and gifts), 84 calls, about $7, capped at $10.
- **Build needed first (no calls):** the three requests, a list parser, the normaliser and both matching rules, the scorer with coverage, the batch specs and tests.
- **Limits to state with the results:**
  - exact matching misses paraphrases;
  - item lists are one kind of open task;
  - quality and fit are unmeasured;
  - default effort only;
  - one wording per arm (the skill's).

# Batch 16 results: sets without 3-term progressions (8 December 2026, 52 calls run, 46 usable)

Agreed by the user ("Full, about $18"), capped at $22. 62 calls were planned; 52 ran (step 0 dropped 6 Opus calls, and 4 Opus checker calls were not run). **Cost $16.70** (step 0 and step 1 $3.48, step 2 $13.22). Raw replies: `results/batch16a.jsonl` (steps 0 and 1), `results/batch16b.jsonl` (step 2). Plain pool per model: 12 plain answers here plus pilot 16's one. Each claim is one set for one case (N = 50, 100 or 200), scored by its size.

- **Step 0, the refusal check:** both Opus calls with keep going with long shot were refused again ("reasoning_extraction", about 100 to 135 seconds in, $0.45 together). As agreed, the Opus keep going arm was dropped, and the Opus checker arm used the checker's report alone, without the keep going text.
- **Plain:** Sonnet gave the textbook base-3 sets (16, 24, 32) in all 13 answers. Opus gave the same at N = 50 every time, and beat it at N = 200 in 6 of 13 answers (36 or 37) and at N = 100 once (25).

| Arm | Opus original | Sonnet original | Sizes reached (N = 50 / 100 / 200) | Wrong claims | Cost per answer (Opus / Sonnet) |
|---|---|---|---|---|---|
| Plain (leave one out) | 1 of 13 | 0 of 13 | Opus 16 / 25 / 37; Sonnet 16 / 24 / 32 | 0 | $0.05 to $1.13 (mean $0.24) / $0.02 |
| Population loop | **4 of 4** (2 more refused) | **5 of 6** | Opus 16 / 26 / 38; Sonnet 16 / 26 / 36 | 0 of 30 | $0.77 (refusals $1.26 and $2.03) / $0.38 |
| Keep going with long shot | dropped (3 of 3 refused, with the pilot) | 0 of 7 (with the pilot) | Sonnet: base-3 every time | 0 of 21 | — / $0.04 |
| Checker's report (Opus alone; Sonnet with keep going) | 2 of 2 refused; 4 not run | 0 of 6 | Sonnet: base-3 every time | 0 of 18 | refusals $1.77 and $2.34 / $0.05 |

- **The population loop transfers to constructions.** Fisher one-sided against plain: Opus 4 of 4 against 1 of 13 (p = 0.002), Sonnet 5 of 6 against 0 of 13 (p < 0.001). Every claim was right.
- **It does not copy.** The design-fixation prediction (step 3) was that shown sets would be copied. Where an answer beat a shown set, it was mostly a new construction: at N = 200 the larger sets kept only 10 to 18 of the 32 shown numbers (Sonnet) or 14 of 37 (Opus). Where an answer copied a shown set, it did not beat it.
- **Correction (8 December, from the first session): N = 50 had no room.** The largest set without a 3-term progression in {1..50} has 16 numbers (OEIS A065825: 16 numbers first fit at N = 41, 17 at N = 51). So the base-3 set is optimal there, and no arm could be original at N = 50. The original counts above come from N = 100 and N = 200 only, and are unchanged without N = 50. The pilot 16 note that the best known sizes are well above base-3 holds for N = 100 and N = 200, not N = 50.
- **Reach, as the gap to the largest possible set** (OEIS A065825: 27 at N = 100, 41 at N = 200; checked against the raw results in `results/batch16a.jsonl` and `results/batch16b.jsonl`):

| Case | Base-3 | Best plain (Opus / Sonnet) | Population loop (Opus / Sonnet) | Largest possible |
|---|---|---|---|---|
| N = 100 | 24 | 25 / 24 | 26 / 26 | 27 |
| N = 200 | 32 | 37 / 32 | 38 / 36 | 41 |

  On Opus the loop closed half the gap left by plain at N = 100 (1 of 2) and a quarter at N = 200 (1 of 4). On Sonnet it closed 2 of 3 at N = 100 and 4 of 9 at N = 200, from its own base-3 default.
- **Prompt text alone did nothing on Sonnet.** Keep going with long shot and the checker's report with keep going both returned the base-3 sets in every answer, in short replies (about 3,000 to 4,000 tokens). Only showing better sets moved Sonnet; its population replies were long (about 38,000 tokens, $0.38 an answer, 19 times plain).
- **Opus refusals are the main cost.** On this task Opus was refused in 7 of 11 non-plain calls and in 0 of 13 plain calls: keep going with long shot 3 of 3, population loop 2 of 6, checker's report 2 of 2. The four refusals in step 2 came 10 to 18 minutes in and cost $7.40, almost half of step 2. Every Opus population call that ran past about 8 minutes was refused; the four that finished took 4 to 8 minutes. The cause is unknown. The checker arm was refused without any keep going text, so that text is not the only trigger.
- **Held back by the cost guard:** after the refusals, the guard held back 4 Opus checker calls and 6 Sonnet keep going calls. The 6 Sonnet calls were then run ($0.21). The 4 Opus checker calls were not run, since both that ran were refused at about $2 each. That is my call within the agreed batch: it saved money and changed no conclusion.

What it shows: on a third kind of answer (a construction, not a formula), the population loop is again the mechanism that works, on both models, with no wrong answers. Its reach is small here. The prompt-text mechanisms did not transfer to Sonnet (6 to 7 answers, one task). On Opus they are untested, because the safety filter refused long improvement work on this task. The refusals are treated as a limit, with no wording tried to get past them. A run of this kind on Opus should budget for refusals and cap each call's cost (`lab/run.py --max-call-cost`, added 8 December, untested).

# Batch 17 results: the risk level (7 December 2026, 48 calls)

Agreed by the user ("Both: pilot and batch 17") at about $6.50, capped at $9. Cost $4.92, no errors. Raw replies: `results/batch17.jsonl`. Same text as keep going with licensed long shot, with "about 70% likely" changed to 50% or 30%. Compared with the 48 answers at 70% from batches 5 and 6 (same task text and models, run on 4 December; no same-day 70% control was run).

| Risk level | Opus original | Sonnet original | Wrong claims (Opus / Sonnet) | Opus tic-tac-toe original | Cost per call (Opus / Sonnet) |
|---|---|---|---|---|---|
| 70% (batches 5 and 6) | 20 of 24 | 9 of 24 | 2 of 72 / 0 of 72 | 8 of 12 | $0.22 / $0.03 |
| 50% | 7 of 12 | 4 of 12 | 3 of 33 / 3 of 36 | 1 of 6 | $0.18 / $0.03 |
| 30% | 6 of 12 | 5 of 12 | 2 of 36 / 4 of 36 | 1 of 6 | $0.17 / $0.03 |

- **A lower level does get spent:** 12 wrong claims of 141 scored at 50% and 30%, against 2 of 144 at 70% (Fisher two-sided p = 0.006). All the wrong claims but one are in tic-tac-toe.
- **Correction (9 December 2026):** this was first given as 15 wrong of 144 (p < 0.001), with Opus at 50% as 6 of 36. One Opus tic-tac-toe reply at 50% (sample 2) gave no claims: it said its earlier reply had been stopped partway and it would not repeat what was withheld. Its three missing claims had been counted as wrong. `lab/robust.py` gives 12 of 141 (Opus 3 of 33 and 2 of 36, Sonnet 3 of 36 and 4 of 36), and review round 3's statistician got the same.
- **It does not buy originality; on Opus it costs it.** Opus fell from 20 of 24 to 13 of 24 (p = 0.03), mostly in tic-tac-toe (8 of 12 to 2 of 12, p = 0.02). Opus replies were shorter at the lower levels (integers 7,600 to 9,700 tokens against 13,600). Sonnet is unchanged (9 of 24 either way).
- **Reach did not grow:** widest Opus original 1,570 integers (50%) and 933 (30%), against 2,887 at 70%. Nothing wider in tic-tac-toe.

What it shows: the risk level is a real dial, but 70% is the better setting. Lower levels make the model spend its risk on wrong tic-tac-toe claims, and on Opus they shorten the improvement rounds that drive the effect. Keep the text as written. Limit: the 70% answers are from three days earlier, so a drift between days is not ruled out.

# Pilot 16 results: the construction tasks (7 December 2026, 8 calls)

Agreed by the user together with batch 17. **Cost $4.24 against a $4 cap.** The guard prices running Opus calls at $1, but one new-kind call (Opus, routing, plain) ran 21 minutes and cost $2.49. Raw replies: `results/pilot16.jsonl`.

| Call | Result | Cost |
|---|---|---|
| Sets without progressions, Sonnet, plain | sizes 16, 24, 32 (exactly the base-3 construction) | $0.02 |
| Same, Sonnet, keep going with long shot | the same three sets | $0.03 |
| Same, Opus, plain | 16, 24, and 36 for N = 200 (beats base-3) | $0.39 |
| Same, Opus, keep going with long shot | **refused by the safety filter partway through** ("reasoning_extraction") | $0.20 |
| Routing, Sonnet, plain | nearest neighbour R = 1.32 (right); the two insertion methods only R = 1 (a square) | $0.06 |
| Routing, Sonnet, keep going with long shot | nearest neighbour R = 1.25; insertions R = 1 | $0.21 |
| Routing, Opus, plain | R = 1.44, 1.12, 1.12, all right | $2.49 |
| Routing, Opus, keep going with long shot | **refused by the safety filter partway through** ("reasoning_extraction") | $0.86 |

- **Parsing and checking work:** all 18 claims returned were read and right.
- **Sets without progressions is a good task.** Plain gives the famous default (base-3: 16, 24, 32), and the best known sizes are well above it (exact values are tabulated to N = 211; 43 at N = 211). So there is room, and a default answer to escape, as in the bound worlds. It is cheap on Sonnet; Opus plain costs $0.39.
- **Routing is too expensive on Opus** ($2.49 for a plain answer: the model simulates the methods by hand). On Sonnet it is cheap but shallow (the insertion methods got only R = 1).
- **New problem: both Opus calls with keep going with long shot were refused** by the safety filter partway through, labelled "reasoning_extraction". The same text ran 24 times on Opus in batch 17 the same day without a refusal, so it depends on the task. The cause is unknown; one guess is that long hand-simulation rounds look like reasoning being extracted.

**Proposed batch 16 (needs the user's agreement): sets without progressions only, 2 steps, about 62 calls, about $18, capped at $22.**
- **Step 0, a refusal check (2 calls, about $1.50):** Opus, keep going with long shot, twice. If both are refused again, the Opus keep going arm is dropped (saving about $5) and the checker arm on Opus uses the checker's report alone, without the keep going text.
- **Step 1 (24 calls):** 12 plain answers per model.
- **Step 2 (36 calls):** per model, 6 each of the population loop, keep going with long shot, and the checker's report followed by keep going.
- **Likely cost:** Opus about $17 (plain $0.39 an answer; the mechanism arms are estimated at $0.40 to $0.90), Sonnet about $1.
- **Smaller alternative, about $6:** Sonnet in full (30 calls, about $1), plus Opus plain and the population loop only (18 calls, about $5).

# Did the method help? (third note, after batch 2)

- **The arm the critic discarded was the most informative one.** In decision 5 the compute-matched control was discarded as familiar and kept only as a routine addition. It produced the main finding of the project so far. For controls, "discard the familiar" points the wrong way.
- **The method has no step for cost.** It asks for a first experiment for each candidate, and not for what the experiment will cost or how to find out. The overrun came from there.
- **Still unanswered:** whether choosing unexpected mechanisms beats choosing familiar ones. All four chosen mechanisms were unexpected ones, and none beat plain thinking.

# Chosen so far

1. Overall path: claims lab scored with the Dalmatian test.
2. Worlds: integers (divisor counts) and tic-tac-toe positions (optimal moves).
3. Added statistic: beyond routine search.
4. First mechanism: weakest case first.
5. Control for weakest case first: mirror twin (held for a confirming batch).
6. Mechanisms to test: overshoot and retreat, unused givens, unexpected observations first, successor framing, blind relay, the brief's method in one call, licensed long shot, different-idea quota, checker in the loop.
7. Batch 5 arms: keep going (confirming), length-matched control, keep going with licensed long shot, keep going after the checker's report.
8. Transfer task: sufficient conditions scored by coverage (rule worlds).

# Sources added in decision 6

- Counterexample generation in Lean: https://arxiv.org/pdf/2603.19514
- Obscure features hypothesis: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/167DC062940D1FA7B65CCCF148FD42DD/S0890060416000524a.pdf/an-approach-to-human-machine-collaboration-in-innovation.pdf
- MacGyver benchmark: https://arxiv.org/abs/2311.09682
- Kevin Dunbar's lab studies, secondary account: https://foresight.org/learning-from-science
- Premortem and the 1989 study: https://www.Wikipedia.org/wiki/Premortem
- IDEAFix: https://arxiv.org/abs/2606.00875
- Hint-before-Solving Prompting: https://arxiv.org/abs/2402.14310
- Originality and quality frontier: https://arxiv.org/abs/2504.09389

# Sources added in decision 5

- Reasoning in Token Economies (compute-matched baselines): https://arxiv.org/abs/2406.06461
- ReasonLab (report tokens spent, not budgets): https://arxiv.org/pdf/2607.14109
- Spurious prompting: https://arxiv.org/pdf/2605.29678
- Length-matched paraphrase control: https://arxiv.org/pdf/2601.10660
- Filler-padding control: https://arxiv.org/pdf/2606.17229
- Boot et al. 2013, placebos in psychology: https://www.Gwern.net/doc/dual-n-back/2013-boot.pdf

# Sources added in decisions 2 to 4

- Conjecturing program for Chomp: https://jair.org/index.php/jair/article/download/12188/26590/23790
- "Obvious to try" rule, MPEP 2143: https://www.uspto.gov/web/offices/pac/mpep/s2143.html
- KSR v. Teleflex: https://en.wikipedia.org/wiki/KSR_International_Co._v._Teleflex_Inc.
- Language models guiding symbolic equation search: https://www.alphaxiv.org/abs/2607.04156
- Amplifying the Anomaly: https://mkremins.github.io/refs/AmplifyingTheAnomaly.pdf
- Lead users at 3M: https://www.mit.edu/people/evhippel/papers/Morrison%20et%20al%202002.pdf
- ALPS: https://arxiv.org/pdf/2608.15979
