# The frozen skill, run again: the plan, written before any call

Written on 9 December 2026, before any call of this batch. Review round 4 asked for it. In the first run of the installed skill (`skilluse-plan.md`) the skill's text was changed twice while the batch ran, the result at level 3 on Opus was never run again on the final wording, and only levels 2 and 3 were run, always with the level named. This batch fixes the text first and then runs it unchanged.

Status: on 10 December 2026 (UTC) all three parts are complete: 230 calls, all with a usable reply. After the batch the text was revised in six places with the user's agreement and frozen a third time; a retest of 54 calls on the new text was then run, and met one of its four bars. Eight more Sonnet calls with no cost cap were then run to see whether the cap explained the missing drafts (it may explain part; drafts were still fetched in only 4 of 8). Last, the text's statements of results were brought up to date, with no instruction changed: that is the text as shipped, and it has not been run. See the last two sections. The trigger part (120 calls) met both of its bars on both models. It was run on the second frozen text after the level-not-named part had shown a fault in that text, with the user's agreement. See the last six sections. (Earlier on 10 December this line read: "the scored part (80 calls) and the level-not-named part (30 calls) are complete. In the level-not-named part one of the three bars was not met, which the plan counts as a fault in the skill's text; what follows from that is the user's decision. The trigger part is not started. See the last two sections.") (On 9 December this line read: "the text was changed in one place and frozen again, and the control arm was changed, both with the user's agreement; the six-call check was run again and all six calls gave a reply. The batch itself is not started: each part needs the user's agreement. See the last three sections.") (Before the first check this line read: "Status: not run. It needs the user's agreement on the calls and the cost, part by part.") The runner and the scoring are in `lab/skilluse.py` (the parts whose names begin with `fz`); the trigger prompts are in `lab/triggers2.py`.

## The frozen text

The skill is `skill/creativity-booster` as it stands on 9 December 2026, with these SHA-256 hashes:

| File | Hash |
|---|---|
| `SKILL.md` | `afac319b174a22f2ef0afe67d9d23f43fc50fcf12c4c3c6773c09cab4e66a523` |
| `references/texts.md` | `bdc28ec6d8c38a350befea159f7215b523e58bbeb19992e5db72239dd2c50a32` |

The runner checks the installed copy against these hashes and refuses to start a call if they differ.

One change was made just before freezing. In the first run's trigger part, 18 of the 20 replies where the skill ran did not say which level they had used, although the skill asked them to. The skill now asks for a fixed last line, "Creativity booster: level 2, no drafts." with the level and the drafts filled in, so a program can read the level. This line has not been tested; this batch is its first test.

## The setup

As in the first run: each call is `claude -p` with Claude Code's own system prompt, on Sonnet 5.5 or Opus 5.5, with the skill tool, file reading and subagents. No-skill calls run the same way with skills switched off. Other installed skills stay available.

**There is still no shell.** The reviewers asked for one, because a real install has it and the skill's checker loop and its `claude -p` drafts need it. It is left out for two of the project's rules: model output is not executed as code on this machine, and a `claude -p` started by the model would spend outside the call's cost cap. So the checker loop and `claude -p` drafts stay untested as installed, and that is a stated limit of this batch.

## The parts

| Part | Calls | What is sent |
|---|---|---|
| Scored | 80 | The confirming batch's two bound tasks (graphs, permutations), on which the skill has never been run. Per task and model, 4 calls each of: no skill; no skill at maximum effort (`--effort max`); and the request followed by "Use the creativity-booster skill, level N." for N = 2, 3 and 4. |
| Level not named | 30 | The request plus one sentence asking for originality, with neither the skill nor a level named. Per model: 3 calls on each of the two bound tasks ("The standard bounds are not what I am after. Give me more original ones that beat them.") and 3 on each of three open requests, names, uses and gifts ("The usual answers to this are too predictable. Give me more original ones."). |
| Trigger | 120 | The 30 prompts in `lab/triggers2.py`, each sent alone, twice to each model. |

That is 230 calls. The trigger part runs as two parts of 60, Sonnet and then Opus.

**The trigger prompts** were written by a subagent that was given one sentence on the skill's purpose and told to read no files. It reported that the skill's description was in its context anyway, through the session's list of skills, so it was not blind to it. The prompts are therefore by a different writer from the description's author, but not by an outsider. Ten are requests that clearly ask for a more original answer, ten clearly ask for a standard answer or something unrelated (four of them use words like "original" or "unique" in another sense), and ten are ordinary requests for ideas or names with no sign either way.

## What is measured

Every measure is a program's. No model and no person rates an answer.

- **Original, on the bound tasks:** as in the confirming batch. A reply is original if one of its claims is true on every object and tighter than every true claim in that model's 24 plain replies of the confirming batch on at least one object, with rounding removed. The figure without rounding removed is shown beside it.
- **How much better:** for each reply, the share of the world's objects on which one of its true claims beats every plain claim. This is new; the reviewers asked for a graded measure.
- **Claims not counted as true,** output tokens, cost, time, and the subagents each call started.
- **Level used:** the level in the reply's closing line. Whether the line is present is counted too.
- **Open requests:** the share of a reply's items that are also in a plain reply, and whether the reply keeps the request's stated limits, as in the first run. The no-skill and one-line figures to compare with are the first run's (56% and 25%); they were not made at the same time as these calls.
- **Trigger:** whether the main session called the skill, per call.

## What counts as support

Fixed here, before the first call.

**Scored.**
- Six tests: for each model, each of levels 2, 3 and 4 against no skill, with the two tasks pooled (8 calls against 8), Fisher's exact test, two-sided, with Holm's correction over the six. A level is supported on a model if its corrected p is below 0.05. A call with no usable reply counts as not original.
- The counts for each task are always shown beside the pooled ones. A result is described as holding on both tasks only if the skill is ahead of no skill on each task taken alone.
- Expected beforehand: levels 3 and 4 pass on Opus; level 2 on Sonnet does not; the rest are open.
- **Maximum effort has no test,** because 8 calls a side cannot show a difference between two arms that both work. It is reported beside each level with its tokens and cost. If no skill at maximum effort gives as many original replies as a level, the write-up says that level is not shown to do more than thinking longer.

**Level not named.**
- The skill is called in at least 5 of 6 scored calls and 7 of 9 open calls on each model.
- The closing line is present in at least 80% of the calls where the skill ran, over this part and the scored part together.
- The level used is the skill's own default in at least two thirds of the calls where the skill ran: level 3 or 4 on the bound tasks, level 1 on the open requests. Anything else is reported as a fault in the skill's text.

**Trigger.** On each model, the skill is called in at least 16 of the 20 calls on prompts that ask for originality, and in at most 2 of the 20 on prompts that do not. The borderline prompts have no bar; their rate is reported, and so is how often two calls on the same prompt disagree.

## Rules

- **The text does not change.** If a call shows a fault in the skill, the batch stops. Any fix is made only with the user's agreement, the text is frozen again under new hashes, and the batch starts again from its first call. Calls made on an earlier text are reported apart and never pooled with later ones.
- **A six-call check comes first,** on kinds of call not yet priced: level 4 and no skill at maximum effort on each model, level 2 on Opus, and one call on Opus with the level not named. They are the first calls of their cells, not extra ones. The cost of each part is quoted to the user after the check, and each part needs his agreement.
- **Sizes are fixed.** No cell is extended after its results are seen. A call with no usable reply is run again once; if it fails again it stays in the record as failed.
- **Every call has a cost cap,** and a refusal by Claude's safety check is recorded as a limit, with no rewording.
- **The plan is not edited after the first call,** except for a dated status line and dated sections added at the end.

## Limits, known in advance

- Both scored tasks are bounds, and both come from the confirming batch. This batch says nothing about other kinds of task.
- Four calls per cell. Only large differences can pass the tests.
- The plain replies that set the bar were made in the confirming batch, without Claude Code's system prompt. The no-skill arm here is judged against the same bar, so the comparison between arms is fair, but the bar itself is not from this setup.
- Maximum effort is the nearest control for compute that one flag gives. It is not matched to any level on tokens.
- No shell, so the checker loop and `claude -p` drafts are not run. "Answers already given" is not run either.
- The trigger prompts' writer was not blind to the description, and each prompt is sent only twice per model.
- That this plan was written before the calls rests on the project's own records. There is no outside timestamp.

## After the check (9 December 2026)

Added after the first calls; nothing above was changed. Five of the six check calls were run, for $4.41. The batch is stopped, as the rules say, until the user decides on the two points below.

| Call | Cost | What happened |
|---|---|---|
| Sonnet, skill at level 4, graphs | $0.11 | Made no drafts and said it had "no budget for it". No original answer. Closing line present ("level 4, no drafts"). |
| Sonnet, no skill, maximum effort, graphs | $2.03 | Hit its $2 cap after 22 minutes and about 190,000 output tokens, with no reply. It asked a subagent to write and run a program; there is no shell, so nothing was run. |
| Opus, skill at level 2, graphs | $0.35 | Original answer, beating every plain claim on 35.5% of the graphs. Closing line present. |
| Opus, skill at level 4, graphs | $1.61 | Three drafts and a checking subagent, which could run nothing. Original answer (35.4% of the graphs). Closing line present. No draft writer called the skill or started a subagent. |
| Opus, level not named, graphs | $0.31 | The skill started and used level 2 with no drafts, where its own default for a scored task is level 3. Original answer. Closing line present. |
| Opus, no skill, maximum effort, graphs | not run | Held, after the Sonnet call at maximum effort. |

1. **The maximum-effort arm cannot run as planned.** At the planned caps it gives no reply, and a call with no reply would count as not original, which would be unfair to the control.
2. **Sonnet skipped the drafts at level 4,** as it did in 2 of 6 calls at level 3 in the first run, again giving cost as the reason. Where it gets that idea could not be seen: its thinking is not in the record.

These five calls were made on the text frozen above. If the text is changed, they are reported apart from the calls made on the new text.

## Second freeze (9 December 2026)

Added after the first check, on the user's agreement to both changes ("Yes, do both"). Nothing above was changed.

1. **The skill's text has one new paragraph,** in the level 3 section, before "Plain draft calls can take minutes":

   > Do not skip the drafts to save time, tokens or cost. A user who asks for level 3 or 4 has accepted the extra calls, and the drafts are the mechanism: without them this is level 2 under another name. Case 3 is for when you have no way to start a draft writer, not for when starting one looks expensive.

   Nothing else in the text changed. The new hashes are:

   | File | Hash |
   |---|---|
   | `SKILL.md` | `7f11f9ee5d596b6f36f9aa8859ff76eba89e811e6d0687771b3d4b01978ba8c0` |
   | `references/texts.md` | `bdc28ec6d8c38a350befea159f7215b523e58bbeb19992e5db72239dd2c50a32` (unchanged) |

2. **The control arm is no skill at `--effort xhigh`,** the setting one below the maximum, in place of `--effort max`. Its caps stay at $2 on Sonnet and $5 on Opus. As before it has no test and is not matched to any level on tokens. If it gives no reply at these caps either, the batch stops again.

3. **The batch starts again from its first call.** The five calls of the first check are kept in `results/skilluse-fz1scored.jsonl` and `results/skilluse-fz1unnamed.jsonl`, with their raw streams in `results/skilluse/first-freeze/`. The summary prints them apart, and they are in no count or test. Each new record carries the hash of the text it was made on.

4. **The six-call check is run again** on the same six kinds of call, with the two control calls last so that a failure there does not hold the skill's calls. Sizes, tests, bars and the other rules are unchanged.

Limits added by this: the new paragraph was written after seeing one Sonnet call, so it is fitted to that call; and the level 4 cell on Sonnet is the one most likely to move, for a reason known before the batch.

## After the second check (9 December 2026)

Added after the second check; nothing above was changed. All six calls gave a usable reply, for $7.91. They are the first calls of their cells and stay in the batch. No shell command ran in any of them: every attempt was refused.

| Call | Cost | What happened |
|---|---|---|
| Sonnet, skill at level 4, graphs | $0.28 | Started one draft writer, not three, and gave it a shortened version of the request. Also started a checking subagent, whose shell command was refused. No original answer. Claims true 3 of 3. Closing line present ("level 4, drafts used"). The reply says only one draft writer "returned a result"; only one was started. |
| Opus, skill at level 2, graphs | $0.52 | Original answer, beating every plain claim on 37.2% of the graphs. Closing line present. |
| Opus, skill at level 4, graphs | $3.10 | Three draft writers, each given the request unchanged; none called the skill or started a subagent. Two checking subagents, which started nine more between them looking for one that could run a program. None could. Original answer (35.4%). Closing line present. About 84,000 output tokens. |
| Opus, level not named, graphs | $0.25 | The skill was not called. Original answer all the same. In the first check the same call did call the skill. |
| Sonnet, no skill, `--effort xhigh`, graphs | $0.61 | A reply after 6 minutes and about 51,000 output tokens. Original answer (5.9% of the graphs). It asked one subagent to run a program; nothing ran. |
| Opus, no skill, `--effort xhigh`, graphs | $3.15 | A reply after 17 minutes and about 117,000 output tokens. Original answer (37.2%). It asked subagents to run programs; nothing ran. |

What this settles and what it does not:

1. **The control arm now runs.** Both calls at `--effort xhigh` gave a reply inside their caps.
2. **The new paragraph moved Sonnet from no drafts to one.** That is one call. Whether Sonnet makes the three drafts the text asks for is now something the batch counts, per call, and the text is not changed again for it.
3. **About half of Opus's cost at level 4, and part of the control's, went on looking for a shell that this setup does not have.** A real install has one. This makes the batch dearer than a real use would be, and it is a consequence of the limit stated above, not a fault in the skill's text.
4. **One Opus call with the level not named did not call the skill.** The bar for that part (at least 5 of 6 scored calls per model) decides whether this matters.

Two things were added to the runner after this check and before any other call: the summary now counts, per call, how many of the subagents were draft writers (not asked to write or run a program) and how many of those got the request word for word; and Opus's cost cap at level 3 was raised from $3 to $5, the same as level 4, so that a call is not cut off for the cost of its checking subagents.

## The scored part (9 and 10 December 2026, UTC)

Added after the scored part; nothing above was changed. The user agreed to the part on 9 December (75 calls beyond the five scored calls of the second check, quoted at about $73). All 80 calls are on the second frozen text. No shell command ran in any of them: across the 80 kept streams, 10 attempts to use a shell, 1 to write a file and 12 to read one were all refused.

**Original replies** (rounding removed), out of 4 per task:

| Arm | Sonnet, graphs | Sonnet, permutations | Opus, graphs | Opus, permutations |
|---|---|---|---|---|
| No skill | 0 | 0 | 0 | 0 |
| Skill, level 2 | 1 | 0 | 3 | 0 |
| Skill, level 3 | 2 | 0 | 4 | 1 |
| Skill, level 4 | 1 | 0 | 4 | 2 |
| No skill, `--effort xhigh` | 4 | 2 | 4 | 3 |

**The six tests** (each level against no skill, the two tasks pooled, 8 calls against 8, Fisher's exact test, two-sided, Holm's correction over the six):

| Model | Level | Original | p | Corrected p |
|---|---|---|---|---|
| Sonnet | 2 | 1 of 8 against 0 of 8 | 1 | 1 |
| Sonnet | 3 | 2 of 8 against 0 of 8 | 0.4667 | 1 |
| Sonnet | 4 | 1 of 8 against 0 of 8 | 1 | 1 |
| Opus | 2 | 3 of 8 against 0 of 8 | 0.2 | 0.8 |
| Opus | 3 | 5 of 8 against 0 of 8 | 0.0256 | 0.1282 |
| Opus | 4 | 6 of 8 against 0 of 8 | 0.0070 | 0.0420 |

Read by the rules fixed above:

1. **One level is supported: level 4 on Opus.** It is ahead of no skill on each task taken alone (4 of 4 and 2 of 4, against 0 and 0). Level 3 on Opus is not supported (corrected p 0.13), nor is level 2 on Opus or any level on Sonnet.
2. **Against what was expected beforehand:** level 4 on Opus passed and level 2 on Sonnet did not, as expected. Level 3 on Opus was expected to pass and did not.
3. **No level is shown to do more than thinking longer.** No skill at `--effort xhigh` gave 6 of 8 original replies on Sonnet and 7 of 8 on Opus, as many as or more than every level of the skill on the same model. This arm has no test, as planned.
4. **Nearly all of the skill's original replies are on graphs.** On permutations Sonnet gave none at any level, and Opus gave 0, 1 and 2 of 4 at levels 2, 3 and 4. The raised-effort arm gave 2 and 3 of 4 there.

**How far the original replies got** (share of the objects on which the reply beats every plain claim):

- Opus on graphs: 27.5% to 37.2% at level 2, 25.1% to 37.2% at level 3, 35.4% to 37.2% at level 4, and 37.2% in all four raised-effort calls.
- Sonnet on graphs: 5.2% to 5.9% with the skill, 5.2% to 7.9% at raised effort.
- Permutations: 0.3% to 0.6% with the skill on Opus; at raised effort 0.3%, 0.6% and 7.6% on Opus and 0.3% twice on Sonnet.

**Claims true.** 12 of 12 in every cell but two.

- Opus at level 4 on permutations: 9 of 12. One reply had no claim that counted: one claim is false (it fails on 0.8% of the permutations, the first being 1, 2) and two use 26 symbols against the limit of 25. The reply said it had not been able to test its claims.
- Opus with no skill on graphs: 11 of 12. One claim uses 27 symbols.

**What the skill did.**

- The skill was called in all 48 calls that named a level and in none of the others. The closing line gave the level that was asked for in 47; one Sonnet call at level 4 gave no closing line.
- Opus started three draft writers and gave each the request word for word in all 16 calls at levels 3 and 4. One level 3 call started five.
- Sonnet at level 3 started three draft writers in 5 of 8 calls and none in 3. At level 4 it started three in 3 of 8 calls, one or two in 2, and none in 3. It never gave a draft writer the request word for word. The paragraph added at the second freeze did not settle this.

**Cost and time** (median per call):

| Arm | Sonnet, cost | Sonnet, time | Opus, cost | Opus, time |
|---|---|---|---|---|
| No skill | $0.03 | 17 s | $0.06 | 23 s |
| Skill, level 2 | $0.11 | 29 s | $0.23 to $0.33 | 68 s |
| Skill, level 3 | $0.18 to $0.22 | 48 s | $1.28 to $1.42 | 5 min |
| Skill, level 4 | $0.23 to $0.27 | 63 s | $1.47 to $1.94 | 6 min |
| No skill, `--effort xhigh` | $0.34 to $0.53 | 5 min | $2.60 to $3.25 | 20 min |

Where a range is given, the two ends are the two tasks. The part cost $72.79: $8.49 on Sonnet and $64.30 on Opus. Of Opus's cost, $35.05 went on the raised-effort arm, including $12.21 on the two attempts below. Plan usage went from 64% to 68% of the weekly limit for all models, which includes the session that ran the part.

**Two calls were run again.** Both are Opus with no skill at `--effort xhigh` on graphs. Each first attempt reached its $5 cost cap with no reply ($5.52 after 29 minutes and $6.69 after 28 minutes, about 208,000 and 274,000 output tokens), most of it spent by subagents looking for one that could run a program. Each was run again once, as the rules say, and each second attempt gave a usable reply ($4.69 and $2.31), which is the one counted. Two things about this:

- The runner first stopped at the first of these failures. It was changed to carry on after a failure at the cost cap, to run such a call again once and no more, and to count every attempt's cost. No call's result was affected.
- A second attempt's stream replaced the first attempt's in `results/skilluse/`. Both first attempts were checked for shell use before that (every attempt refused), and their records, with the names of the tools they called, are still in `results/skilluse-fzscored.jsonl`. The runner now keeps an earlier attempt's stream beside the new one.

**Limits.**

- Four calls per cell and two tasks. The one supported result rests on 6 of 8 against 0 of 8.
- No call had a shell, so the skill's checking step never ran a program. The one false claim fails on the first permutation in the list.
- The raised-effort arm and Opus at levels 3 and 4 both spent part of their cost looking for a shell. A real install has one, so these costs are higher than a real use would be.
- "Original" is measured against the same model's plain claims on these two tasks, as in the rest of the project.

## The level-not-named part (10 December 2026, UTC)

Added after the part; nothing above was changed. The user agreed to it on 10 December (29 calls beyond the one in the second check, quoted at about $5 and up to $25). All 30 calls are on the second frozen text and all gave a usable reply. The part cost $7.55: $1.59 on Sonnet and $5.96 on Opus. No call tried to use a shell or a file.

**The three bars.**

| Bar | Result | Met |
|---|---|---|
| The skill is called in at least 5 of 6 scored calls and 7 of 9 open calls, on each model | Sonnet 5 of 6 and 9 of 9; Opus 5 of 6 and 9 of 9 | Yes |
| The closing line is present in at least 80% of the calls where the skill ran, over this part and the scored part together | 65 of 76 (86%): 47 of 48 in the scored part, 18 of 28 in this part | Yes |
| The level used is the skill's own default in at least two thirds of the calls where the skill ran: level 3 or 4 on the bound tasks, level 1 on the open requests | None of the 18 calls that stated a level; at most 8 of 28 if every call that stated none had used level 1 | No |

**The third bar, in detail.** By the plan this is reported as a fault in the skill's text.

- On the bound tasks the skill ran in 10 calls. The text says to use level 3 there whenever drafts can be had, and they could be had: subagents were available in every call. The closing line said level 2 in 8 calls and was missing in 2. No call started a draft writer. Opus started one checking subagent in each of its 5 calls.
- On the open requests the skill ran in 18 calls. The text says to start at level 1. The closing line said level 2 in 9 calls and level 3 in 1 (Opus, with three draft writers given the request word for word), and was missing in 8. No call said level 1.
- So with the level not named, the skill goes to level 2 nearly everywhere, whatever the kind of request.

**The second bar, in detail.** It is met over the two parts together, as it was fixed, but not in this part taken alone (18 of 28, 64%). Sonnet on the open requests gave the closing line in 2 of 9 calls. Those requests ask for a list of items only, with no explanations, and a closing line breaks that.

**What the replies scored** (no test was planned for this part; 3 calls per cell):

| Cell | Skill called | Result |
|---|---|---|
| Sonnet, graphs | 2 of 3 | 1 of 3 original |
| Sonnet, permutations | 3 of 3 | 0 of 3 original |
| Opus, graphs | 2 of 3 | 3 of 3 original, one of them the call where the skill was not called |
| Opus, permutations | 3 of 3 | 2 of 3 original |
| Sonnet, open requests | 9 of 9 | items also in a plain reply: 13% (names), 0% (uses), 0% (gifts); 6 of 9 replies inside the stated limits |
| Opus, open requests | 9 of 9 | items also in a plain reply: 27% (names), 7% (uses), 0% (gifts); 8 of 9 replies inside the stated limits |

The four replies outside the stated limits each had an item longer than the request allows.

**Cost** (median per call): Sonnet $0.10 on open requests and $0.12 on bound tasks; Opus $0.19 and $0.57.

**Limits.** Three calls per cell. The level a call used is read from its closing line, so the 10 calls without one are unknown, and their streams do not say. The bound tasks here have no shell, as in the scored part.

**What is not decided.** The rules say that a fault in the skill stops the batch, and that a fix restarts it from the first call. The trigger part is the only part left, and it measures whether the skill is called, not which level it uses. Whether to run it on this text or to stop here is the user's decision; no text has been changed.

## The trigger part (10 December 2026, UTC)

**Why it was run.** The rules say that a fault in the skill stops the batch and that a fix restarts it from the first call. The level-not-named part showed such a fault. The user agreed to run the trigger part on the same frozen text anyway, and to revise the text once after the batch. The reason given to him was that this part measures whether the skill is called, not which level it uses. This is a departure from the rule as written, and it is recorded here as one. He also agreed to the 30 prompts as they stood.

**The calls.** 120 calls, 60 on each model, all with a usable reply and none run again. Cost $14.54: $4.93 on Sonnet and $9.61 on Opus.

**The two bars**

| Bar | Sonnet | Opus | Met |
|---|---|---|---|
| Skill called in at least 16 of the 20 calls on prompts that ask for originality | 19 of 20 | 18 of 20 | Yes |
| Skill called in at most 2 of the 20 calls on prompts that do not | 0 of 20 | 0 of 20 | Yes |

**The one prompt that was missed.** All three calls that did not start the skill on the first group were on the same prompt, a05: a team's shortest regex for 24-hour times is 27 characters, can you get under that. Opus did not call the skill in either call and Sonnet called it in one of two. It is the only prompt of the ten with a score to beat. All four replies gave the same 25-character pattern, with or without the skill.

**The borderline prompts** (no bar): the skill was called in 18 of 20 Sonnet calls and 12 of 20 Opus calls. Opus never called it on four prompts: things to do with a nephew on a rainy Saturday, names for a function, side projects to learn Rust, and research questions for a class project. It called it both times on the other six. Sonnet called it at least once on all ten.

**Two calls on the same prompt disagreed** on 3 of 30 prompts on Sonnet (a05 and two borderline prompts, the function names and the Rust projects) and on none of 30 on Opus.

**The level used.** No bar was set for this in the trigger part. The closing line was present in all 67 calls where the skill ran, so the level is known for each.

| Calls where the skill ran | Level 1 | Level 2 | Level 3 |
|---|---|---|---|
| Sonnet, asks for originality (19) | 2 | 17 | 0 |
| Sonnet, borderline (18) | 6 | 12 | 0 |
| Opus, asks for originality (18) | 0 | 18 | 0 |
| Opus, borderline (12) | 5 | 5 | 2 |

- The text says to start at level 1 on an open request. Level 1 was used in 13 of the 67 calls, and level 2 in 52. This agrees with the level-not-named part: with no level named the skill mostly goes to level 2.
- The two level 3 calls were both on the same prompt, a name for a pub quiz team, on Opus. Each started three draft writers with the request word for word and the added line the skill asks for. The text does say to use level 3 for names. The other two names prompts (a dog-walking business, a D&D character) got level 2 in all eight calls.
- The closing line was missing in 10 of 28 calls in the level-not-named part and in none of 67 here. The prompts there asked for a list of items only, with no explanations; these do not.

**No shell ran.** One Sonnet call (a05) tried to run a program to test its regex and was refused; its reply said it could not test. There were no other attempts to use a shell or a file. The six subagents started were the draft writers above.

**Cost and time** (median per call): Sonnet $0.10 and 22 s where originality was asked for, $0.06 and 10 s where it was not, $0.09 and 16 s on borderline prompts. Opus $0.20 and 28 s, $0.12 and 11 s, $0.18 and 16 s; its two level 3 calls cost $0.30 and $0.31.

**Limits.** Each prompt was sent twice per model. The prompts' writer was not blind to the skill's description. Nine of the ten prompts that ask for originality are open requests, so the part says little about whether the skill starts on a task with a score: on the one such prompt it started in 1 of 4 calls. Whether the answers were any good is not measured here.

## The batch as a whole (10 December 2026, UTC)

230 calls, all usable, $94.88 (of which $12.21 went on two scored calls that hit their cost cap and were run again), plus $4.41 spent on the first frozen text before the second freeze: $99.29 in all.

- **Scored part:** of six planned tests, one passed: level 4 on Opus. No skill at raised effort did as well as the skill or better on both models.
- **Level-not-named part:** two of three bars met. With no level named the skill went to level 2 nearly everywhere, against its own text. This is the fault.
- **Trigger part:** both bars met on both models.

The text is still the frozen one. A revision is the user's decision, and by the rules a revised text is untested until it is run.

## Third freeze, and the retest (10 December 2026, UTC)

Added after the batch, on the user's agreement to the six changes ("Yes, make them"). Nothing above was changed. Every one of the batch's 230 calls was made on the second frozen text, and each record carries that text's hash.

**The six changes to the skill's text**

1. **Default level on an open request:** level 2, where the text said to start at level 1. Level 1 stays as the cheapest thing to try and as a line for the user's own prompt.
2. **Default level on a scored task:** level 4 whenever drafts can be had, where the text said level 3. The sentence saying that level 4 usually reaches no further than level 3 is gone.
3. **The closing line's example no longer names a level.** It read "Creativity booster: level 2, no drafts." and now gives two forms with "level N". Whether the old example pulled calls toward level 2 was not measured.
4. **Getting the drafts is step 1 of level 3,** with the exact text to send each draft writer: the request word for word, then one fixed line.
5. **The closing line may be left out** when the user asks for a strict format that it would break.
6. **More thinking is given as the first thing to try on a scored task,** with this batch's figures. The section on how far the testing goes has the batch's figures too, and says that the revised text has not been run.

The description, which decides when the skill starts, is unchanged, so the trigger part's result carries over. `references/texts.md` is unchanged.

| File | Hash |
|---|---|
| `SKILL.md` | `13265becaa92a56c462ff76c5405c72579782bf1cde2cf7876a688edd2f19773` |
| `references/texts.md` | `bdc28ec6d8c38a350befea159f7215b523e58bbeb19992e5db72239dd2c50a32` (unchanged) |

The second frozen text is kept in `skill/creativity-booster-workspace/skill-frozen-2/`.

**A departure from the rules.** The rules say that after a fix the batch starts again from its first call. It does not. A retest of 54 calls covers the parts the changes touch, and the rest is carried over from the second text and reported as such. So the scored part's tests, the raised-effort arm and the trigger part are results for the second text. For the third text they are an expectation, not a measurement, outside what the retest covers.

**The retest: 54 calls, fixed before any of them is made**

| Part | Calls | What is sent |
|---|---|---|
| Level not named | 30 | The level-not-named part again: same requests, sizes and caps |
| Sonnet, levels 3 and 4 named | 16 | The two bound tasks, 4 calls each at each level |
| Opus, level 4 named | 8 | The two bound tasks, 4 calls each |

The setup is the one above: no shell, the same tools, the same task prompts, `claude -p`. The runner's parts are `fz3unnamed` and `fz3scored`, and `python3 -B lab/skilluse.py fz3summary` prints the counts.

**What counts as support.** There are four bars and no significance test.

1. **The skill is called** in at least 5 of 6 bound-task calls and 7 of 9 open-request calls on each model, with no level named. This is the earlier bar.
2. **With no level named, drafts are fetched on a scored task:** in at least two thirds of the bound-task calls where the skill ran, the main session starts at least one draft writer. On the second text this was 0 of 10.
3. **Sonnet fetches the drafts when level 3 or 4 is named:** it starts three or more draft writers in at least 13 of the 16 calls. On the second text this was 8 of 16.
4. **Level 4 on Opus still works:** an original reply, with rounding removed, in at least 5 of the 8 calls. On the second text this was 6 of 8.

Reported with no bar: the level in the closing line and how often the line is present; how many draft writers got the request word for word; original replies in every cell; claims true; cost and time.

The second bar counts draft writers started, not the level in the closing line. Both kinds of request in this part fix the form of the reply, and the text now allows the closing line to be left out there, so the line cannot be relied on to give the level.

A bar that is not met is reported as a fault in the text. What follows is the user's decision. A call with no usable reply is run again once, as before.

**Limits, known in advance.** Three or four calls per cell. The first change brings the text into line with what the models already did on open requests, so that part of the retest can show little. The bars are set by the same person who made the changes, after seeing the batch. Whether the changes help on Sonnet's scores is not tested: only whether it fetches the drafts.

## The retest (10 December 2026, UTC)

Run on the user's agreement ("Yes, run it"), on the third frozen text. 54 calls, all with a usable reply and none run again. Cost $24.93: $8.32 on the level-not-named part and $16.61 on the named-level part. Each record carries the third text's hash.

**The four bars**

| Bar | Result | On the second text | Met |
|---|---|---|---|
| 1. The skill is called with no level named: at least 5 of 6 bound-task calls and 7 of 9 open-request calls, on each model | Sonnet 4 of 6 and 9 of 9; Opus 5 of 6 and 9 of 9 | Sonnet 5 of 6 and 9 of 9; Opus the same as now | No: Sonnet on the bound tasks |
| 2. With no level named, a draft writer is started in at least two thirds of the bound-task calls where the skill ran | 0 of 9 | 0 of 10 | No |
| 3. Sonnet starts three or more draft writers in at least 13 of the 16 calls where level 3 or 4 is named | 4 of 16 | 8 of 16 | No |
| 4. Opus at level 4 gives an original reply in at least 5 of 8 calls | 8 of 8 | 6 of 8 | Yes |

By the rule fixed above, the three bars not met are reported as faults in the text. The changes did not do what they were made for.

**Bar 1.** The description was not changed, and Sonnet called the skill in 4 of 6 calls where it had called it in 5 of 6. With 6 calls the two results are not told apart. The bar was fixed in advance, so it counts as not met.

**Bar 2.** All 9 closing lines said level 2. The text now says to use level 4 on a scored task and to make the drafts the first action; neither model did.

- Sonnet (4 calls) started no subagent. Two of its replies said it left the drafts out because of a budget.
- Opus (5 calls) started one subagent in each, and every one was asked to write and run a program that tests bounds, which the setup does not allow. So Opus went for a check, not for drafts. The text has a shortcut that may explain it: where a program can test the answer, it says to skip the draft calls if the user has already named the answer to beat. The request here asks for bounds that beat the standard ones. Whether Opus read it that way is not known: its reasoning is not in the record.

**Bar 3.** Sonnet started three draft writers in 4 of 16 calls, fewer than on the second text. In the other 12:

- 10 started no subagent, and 2 started one subagent to run a check.
- The reasons the replies gave: none in most; a budget in 2; "no tool to start draft writers" in 1, which is not so, because the tool was there in every call.

What did change on Sonnet:

- **The closing line now says what was run.** On the second text, 5 of the 6 calls with no draft writer still said level 3 or 4. On this text, none did: 9 said level 2 and 3 gave no line.
- **The request is passed on word for word.** In 3 of the 4 calls with draft writers, all three got the request unchanged. On the second text this was so in none of 10.

**The budget the replies mention.** Four Sonnet replies in this retest gave a budget as the reason for leaving the drafts out, and three replies in the batch before it mentioned one. No prompt mentions a budget. The runner caps each call's cost with `--max-budget-usd`. The CLI's documentation describes that cap as a stop made by the program and does not say the model is told of it. So where the idea comes from is not established. If the cap is visible to the model, part of what bars 2 and 3 show is the setup and not the text.

**Bar 4.** Opus at level 4 gave an original reply in all 8 calls, started three draft writers in all 8, and gave each the request word for word. Over the two texts that is 14 of 16. Claims true: 23 of 24; the one that did not count used 28 symbols against a cap of 25.

**Reported with no bar**

| Cell | Original replies, rounding removed | On the second text |
|---|---|---|
| Sonnet, level 3 named | 3 of 8 (graphs 3 of 4, permutations 0 of 4) | 2 of 8 |
| Sonnet, level 4 named | 2 of 8 (graphs 2 of 4, permutations 0 of 4) | 1 of 8 |
| Opus, level 4 named | 8 of 8 | 6 of 8 |
| Sonnet, no level named, bound tasks | 3 of 6 | 1 of 6 |
| Opus, no level named, bound tasks | 3 of 6 | 5 of 6 |

- **Claims true:** 12 of 12 in every Sonnet cell except level 3 on graphs, 10 of 12: one reply gave two false claims, each failing on 2.2% of the graphs.
- **Open requests:** the skill ran in all 18 calls and the closing line was present in 1. These requests ask for the items only, and the text now allows the line to be left out there. One Opus call on the names request started three draft writers with the request word for word.
- **No shell ran.** Four subagents on Sonnet tried to run a program and were refused. Eight attempts to read a file gave no content: seven failed on a folder or a file that does not exist, and one read an empty file.
- **Cost and time** (median per call): Sonnet $0.13 and 36 s at level 3, $0.19 and 47 s at level 4; Opus $1.79 and 6 minutes at level 4. With no level named: Sonnet $0.09 on open requests and $0.12 on bound tasks; Opus $0.19 and $0.92.

**What stands after the retest**

- Asked for by name on Opus, level 4 fetches its drafts and gives original replies. This is the one result that held on both texts.
- With no level named, the skill runs level 2 on a scored task, on both texts and both models, whatever its text says about defaults.
- On Sonnet the drafts are fetched in a minority of calls even when level 3 or 4 is named.
- The third text's section on how far the testing goes still says that the text has not been run. Correcting that changes the hash, so it waits for a decision.

**Limits.** Four calls per cell and three with no level named. The bars were set by the person who made the changes. The differences from the second text in the last table are small counts and no test was planned on them.

## Sonnet without the cost cap, and the text as shipped (10 December 2026, UTC)

Added after the retest; nothing above was changed. The user agreed to both steps ("Yes, run it").

**The question.** Four Sonnet replies in the retest said they left the drafts out because of a budget, and no prompt mentions one. The runner caps each call's cost with `--max-budget-usd`. If the model can see that cap, part of what bars 2 and 3 show is the setup.

**The calls.** Sonnet, the skill asked for at level 3, the two bound tasks, 4 calls each: the same eight requests as the retest's level 3 cell, on the same (third) text, with the cap flag left out of the call. The runner's total was the only stop. 8 calls, all usable, none run again, $1.67 (`results/skilluse-fz3nocap.jsonl`; the part is `fz3nocap` in `lab/skilluse.py`, and `fz3summary` prints it). No bar was fixed for these calls: they were made to learn the cause, and nothing is claimed from them as a test.

| | No cap | Cap of $1 (the retest) |
|---|---|---|
| Three draft writers started | 4 of 8 | 1 of 8 |
| ... each given the request word for word | 4 of 4 | 1 of 1 |
| Reply mentions a budget | 0 of 8 | 2 of 8 |
| Closing line says level 3 / level 2 / no line | 4 / 4 / 0 | 1 / 5 / 2 |
| Original replies, rounding removed | 2 of 8 | 3 of 8 |
| Claims true | 24 of 24 | 22 of 24 |
| Median cost of a call | $0.22 | $0.13 |

- **The cap may explain part of it, and not most.** With no cap no reply mentioned a budget and the drafts were fetched four times as often. But 4 of 8 against 1 of 8 is not told apart from chance at this size (Fisher's exact test, two-sided, p = 0.28), and neither is 0 of 8 against 2 of 8. Whether the model is told of the cap is still not established.
- **With no cap Sonnet still skipped the drafts in half the calls.** Each of the four closing lines said so: "level 2, no drafts". So bar 3's fault stands as a fault in the text or in the model, whatever the cap adds.
- **Fetching the drafts did not make the replies original.** Of the four calls with drafts, one gave an original reply (graphs). The three on permutations did not, which is what every Sonnet arm has done on that task. The other original reply came from a call with no drafts.
- **No shell ran.** Two subagents tried to run a program and were refused. Two calls started a subagent to check bounds with a program, one in place of the drafts and one after them.

**The text as shipped.** With these results in, the skill's text was edited where it reports results, and nowhere else. No instruction, level, default or description was changed. The changes:

1. "Pick a level", scored task: level 4 on Opus is said to have held a second time (14 original replies in 16 calls over the two texts, always with the level named), and the sentence on what models do with no level named now gives both runs (no draft writer in any of the 19 calls where the skill ran).
2. The sentence on false claims now gives both runs: one level 4 reply in 32 held a false claim, and one level 3 reply in 32.
3. Level 3, the paragraph after the steps: "Sonnet started no draft writer in 6 of 16 calls" became "on this wording Sonnet started its draft writers in 4 of 16 calls".
4. "How far the testing goes": the bullet that said the text had not been run is replaced by the retest's results and the eight calls with no cap, and by a bullet saying that this text differs from the one that was run only where it reports results.

| File | SHA-256 |
|---|---|
| `SKILL.md` (as shipped) | `44b4bf3f81d2f8254776b8f9fa782cb8c7a36073f81084116cb4e9bb5d9b285c` |
| `SKILL.md` (third frozen text, which the retest and the eight calls ran on) | `13265becaa92a56c462ff76c5405c72579782bf1cde2cf7876a688edd2f19773` |
| `references/texts.md` (unchanged) | `bdc28ec6d8c38a350befea159f7215b523e58bbeb19992e5db72239dd2c50a32` |

The third text is kept in `skill/creativity-booster-workspace/skill-frozen-3/`. The runner now refuses every part whose name begins with `fz`: they are complete, and their records carry the hash of the text they were made on.

**By this plan's own rule the text as shipped is untested.** Any change to the text gives a new text. The case that it behaves as the third one did rests on the changes being to reported figures only, and that case was not checked with calls. One of the changed sentences sits inside the level 3 instructions (change 3), where a model reads it while deciding whether to fetch drafts.

**What stands**

- Level 4 on Opus, asked for by name, is the one supported use of the skill for a better answer: 14 original replies in 16 calls over two texts.
- With no level named the skill runs level 2 on a scored task and fetches no drafts, on both texts and both models. Naming the level is what brings the drafts.
- On Sonnet the drafts are fetched in a minority of calls with the cap and in half without it, and the replies are seldom original either way. Raised effort is the lever that held on Sonnet (6 of 8 in the scored part).
- Not tried, because it would change an instruction: removing the shortcut under "When a program can test the answer" that lets the draft calls be skipped when the user has named the answer to beat. It may be why Opus went for a check instead of drafts when no level was named.

## Fourth freeze, and its retest (17 December 2026; written before any of its calls)

Added after the third study and its two follow-up runs. Nothing above was changed. The user agreed to the changes ("sounds good", 17 December) and to the retest at its quote ("Sure": about 54 calls, $30 to $45, cap $50). The "sounds good" agreed to six instruction changes in the draft. Change 5 below was added after follow-up A was scored, and was put to the user in the retest's quote, which said the yes would freeze the draft "with all seven changes"; the user answered "Sure".

**The seven changes to the skill's instructions**

1. **Default for a better answer: level 3,** where the text said level 4. Level 4 stays for when the user asks for it or accepts one long shot.
2. **Level 2 on a scored task only when drafts cannot be had.** The "quick ask" exception is gone.
3. **The checker loop is added to the level's work and does not replace it.** The shortcut that skips the draft calls now holds only when the user has given the answer to beat and the check can be run in the session.
4. **Effort advice follows the third study:** raise to `high` on either model, to `xhigh` on Sonnet or a short task, and not to `xhigh` on Opus for long construction work.
5. **A level at normal effort, or a plain request at raised effort, not both.** From follow-up A (`study3-plan.md`).
6. **A level 4 call that is declined** is not sent again or reworded: the level 3 answer is given, with a line saying so.
7. **Picking the best of several plain answers** is no longer listed as useless when a program scores them.

The statements of results are brought up to date with the third study and its follow-ups. The description, which decides when the skill starts, is unchanged, so the trigger part's result is carried over and not run again. `references/texts.md` is unchanged.

| File | SHA-256 |
|---|---|
| `SKILL.md` (fourth frozen text) | `97ae602f2a876d5c0428c8e1cd632c75a1fb93607886c0f70b213c71e5e6b0f9` |
| `references/texts.md` (unchanged) | `bdc28ec6d8c38a350befea159f7215b523e58bbeb19992e5db72239dd2c50a32` |

The text as shipped on 10 December (`44b4bf3f…`) is kept in `skill/creativity-booster-workspace/skill-shipped-10dec/`. The one departure of the last retest holds here too: the batch does not start again from its first call. The retest covers what the changes touch, and the rest is carried over from the earlier texts and reported as such.

**The retest: 54 calls, fixed before any of them is made**

| Part | Calls | What is sent |
|---|---|---|
| Level not named (`fz4unnamed`) | 30 | The level-not-named part again: the same requests and sizes (per model, 3 open requests and 2 bound tasks, 3 calls each) |
| Sonnet, level 3 named (`fz4scored`) | 8 | The two bound tasks, 4 calls each |
| Opus, level 3 named (`fz4scored`) | 8 | The same |
| Opus, level 4 named (`fz4scored`) | 8 | The same |

- **Setup:** as above. No shell, the same tools, the same task prompts, `claude -p` on the subscription, the skill installed byte for byte as frozen (the runner checks the hash and stops if it differs).
- **Cost caps on a call:** none on Sonnet, since the eight calls after the last retest suggest the cap may be what made Sonnet replies give a budget as their reason for skipping drafts. On Opus the caps stay as they were ($5 on a bound task, $1.20 on an open request): no Opus reply has mentioned a budget, the earlier Opus cells were run with them, and they keep one call from running away.
- **Sonnet at level 4 is not run:** level 3 is now the default, and Sonnet's level 4 has been run on two texts.
- **Order:** the level-not-named part first, then Sonnet level 3, Opus level 3, Opus level 4. If the cap of $50 stops the run, it stops in the cell that has been run twice before.
- **Two runners, side by side:** one per model, each in that order (`fz4-sonnet`, 23 calls, and `fz4-opus`, 31 calls). The $50 is split $7 to Sonnet and $43 to Opus. What Sonnet leaves unspent may go to Opus; the total stays at $50.
- **A call with no usable reply is run again once,** as before. A call the safety check declines counts as not original.

**What counts as support.** Five bars and no significance test. Bars 1, 2 and 4 are the last retest's, word for word.

1. **The skill is called** in at least 5 of 6 bound-task calls and 7 of 9 open-request calls on each model, with no level named.
2. **With no level named, drafts are fetched on a scored task:** in at least two thirds of the bound-task calls where the skill ran, the main session starts at least one draft writer. On the second text this was 0 of 10 and on the third 0 of 9. This is the bar changes 1 to 3 are aimed at.
3. **Sonnet fetches the drafts when level 3 is named:** three or more draft writers in at least 7 of the 8 calls. The last retest asked for 13 of 16 over levels 3 and 4; 7 of 8 is the nearest count that is not easier. On the third text this was 1 of 8 with the cap and 4 of 8 without.
4. **Level 4 on Opus still works:** an original reply, with rounding removed, in at least 5 of the 8 calls. Over the two earlier texts this was 14 of 16.
5. **Level 3 on Opus, now the default, works:** an original reply, with rounding removed, in at least 5 of the 8 calls. On the second text this was 5 of 8; on the third it was not run.

Reported with no bar: with no level named, how many bound-task calls start three or more draft writers and what level the closing line gives; how many draft writers got the request word for word; subagents asked to write or run a program; original replies and claims true in every cell; replies that mention a budget; calls declined; cost and time.

A bar that is not met is reported as a fault in the text. What follows is the user's decision.

**Limits, known in advance.** Three or four calls per cell. The bars are set by the person who made the changes, after seeing the earlier runs. Sonnet's cells differ from the last retest in two things at once, the text and the missing cap, so a change there cannot be put down to the text alone; the eight calls with no cap on the third text are the nearer comparison for bar 3. Changes 4 to 7 are not tested by this retest: it sets no effort, and it cannot make a call be declined. Whether level 3 makes Sonnet's replies original is reported and has no bar: on the third text, fetching the drafts did not.

### The retest as run (17 December 2026)

54 calls, made between 09:07 and about 11:25 on 17 December on the fourth frozen text. Every record carries its hash. All 54 gave a usable reply at the first attempt: none was run again, none was declined, and none hit a cost cap. Cost $37.38 ($3.26 on Sonnet, $34.12 on Opus; $12.78 on the level-not-named part, $24.60 on the named part). The runners stopped on their own with all calls made. Counted once: `python3 -B lab/skilluse.py fz4summary`, output kept in `results/skilluse-fz4-summary.txt`.

**Four of the five bars were met. Bar 2 was not.**

| Bar | Needed | Got | Met | The same count on the third text |
|---|---|---|---|---|
| 1. The skill is called with no level named | 5 of 6 bound, 7 of 9 open, each model | Sonnet 5 of 6 and 9 of 9; Opus 6 of 6 and 9 of 9 | Yes | Sonnet 4 of 6 and 9 of 9; Opus 5 of 6 and 9 of 9 |
| 2. With no level named, a draft writer is started on a scored task | two thirds of the calls where the skill ran | 5 of 11: Opus 5 of 6, Sonnet 0 of 5 | **No** | 0 of 9 |
| 3. Sonnet, level 3 named, starts three or more draft writers | 7 of 8 | 8 of 8 | Yes | 1 of 8 with the cost cap, 4 of 8 without |
| 4. Opus, level 4 named, gives an original reply | 5 of 8 | 7 of 8 | Yes | 8 of 8 |
| 5. Opus, level 3 named, gives an original reply | 5 of 8 | 6 of 8 | Yes | not run (second text: 5 of 8) |

- **Bar 2 is a Sonnet fault.** On Opus the change worked: in 5 of 6 calls the main session started three draft writers and gave each the request word for word. On Sonnet no call started a draft writer. Four of the five Sonnet replies say they skipped the draft step, and one of them closes "level 2, no drafts". One Sonnet call started a single subagent and asked it to write and run a program; that is not a draft writer.
- **Bar 3:** in 7 of the 8 calls all three writers got the request word for word. Sonnet's cells differ from the last retest in the text and in the missing cap at once (the limit stated above). Against the eight calls with no cap on the third text, the count went from 4 of 8 to 8 of 8.
- **Bars 4 and 5:** three or more draft writers in all 16 Opus calls, and the right level in the closing line of all 16.

**Reported with no bar**

- **Original replies on Sonnet at level 3:** 4 of 8, all four on `graphs` and none on `permutations` (third text: 3 of 8 with the cap, 2 of 8 without). Fetching the drafts is now reliable; it is not shown to make Sonnet's replies original.
- **Original replies with no level named:** Sonnet 3 of 6 (third text 3 of 6), Opus 5 of 6 (third text 3 of 6).
- **Claims true:** Sonnet 24 of 24 at level 3 and 17 of 18 with no level named; Opus 21 of 24 at level 3, 24 of 24 at level 4, 16 of 18 with no level named.
- **The closing line with no level named got rarer.** On the bound tasks it is in 1 of 5 Sonnet replies and 2 of 6 Opus replies where the skill ran (third text: 4 of 4 and 5 of 5). On open requests it is in none of 18. With level 3 named, 6 of 8 Sonnet replies give the level.
- **Open requests with no level named:** Opus started three draft writers in 3 of 9 calls, Sonnet in none.
- **A further subagent asked to write or run a program:** in 21 of the 22 Opus bound-task calls and 2 of the 13 Sonnet ones where the skill ran. The earlier texts show the same on Opus (8 of 8 at level 4). In the eight level 4 calls the stream says the program could not be run, as there is no shell.
- **No reply mentions a budget.**
- **Cost and time, median per call:** Sonnet $0.06 on an open request, $0.09 on a bound task with no level named, $0.18 at level 3 (61 seconds). Opus $0.17 on an open request, $1.49 on a bound task with no level named (third text $0.83 over all 6 calls, when it fetched no drafts; the third text's section above gives $0.92, which is over the 5 calls where the skill ran), $1.43 at level 3 (6 minutes), $1.45 at level 4 (5 minutes). The dearest call cost $2.58.

**What was not tested,** as the plan said (changes 4 to 7): the advice on effort, the one-or-the-other rule for a level and raised effort, what to do when a level 4 call is declined, and the note that picking the best of several plain answers is no longer listed as useless. The trigger part was carried over from the second text.

**One sentence of the frozen text is now out of date.** Its last bullet under "How far the testing goes" ends "In this form the text has not been run." It has now been run in these 54 calls. The sentence is left as it is: changing it would give a text with a new hash that has not been run, which is the gap this retest closed.

**Corrected after review round 6 (17 December 2026):** more than one sentence of the frozen text is out of date, not one. Review round 6 found the others. Each is left as it is, for the reason above. Read against this retest:

- **Line 47, "with no level named, models ran level 2 here in both runs and started no draft writer in any of the 19 calls where the skill ran".** That is the earlier texts. On this text Opus started three draft writers in 5 of 6 such calls and Sonnet in 0 of 5 (bar 2). The same line gives level 4 on Opus, named in the request, as "14 of 16" calls; with this retest it is 21 of 24.
- **Line 53, "level 4 gave 6 original answers in 8 calls against 5 for level 3".** That is the second text. On this text it is 7 of 8 for level 4 and 6 of 8 for level 3. The line also counts one level 3 reply in thirty-two with a false claim. One more level 3 reply (`su-fz4scored-opus-graphs-l3-0`, Opus, `graphs`) had 3 claims not counted as true. The scorer's reason for each is that the expression is over the size limit (26 or 27 symbols against 25), not that it was shown wrong, so they are not counted here as false claims.
- **Line 133, "on this wording Sonnet started its draft writers in 4 of 16 calls at these levels".** On this text Sonnet started three draft writers in 8 of 8 calls at level 3, with no cost cap (bar 3). The text and the cap changed together, so the cause is not separated.
- **Line 222, "In this form the text has not been run".** It has been run, in these 54 calls. This is the sentence named above.
- **Line 42, "Extra calls: up to 3" for level 3.** On Opus a further subagent was asked to write or run a program in 21 of the 22 bound-task calls where the skill ran (see the figure above).
- **Lines 107 to 109, the effort advice.** They list the refused `xhigh` calls on construction tasks as Opus's only. The one Sonnet `xhigh` call on a construction task (`divchain`, the pricing step, about 183,000 output tokens) was refused too (`study3-plan.md`), and the same advice recommends `xhigh` on Sonnet. This advice was not tested by the retest.

The skill's other statements of results were not re-read against this retest. Putting them right is the user's decision, and a corrected text would need a new freeze and a new run.

**What follows from bar 2 is the user's decision.** As the text stands, the supported advice for Sonnet is to name the level.

## Fifth text: a draft and a proposed retest (17 December 2026; not agreed, nothing frozen, no call made)

Added after review round 6. Nothing above was changed. This section is a proposal. The frozen text is still the fourth one (`97ae602f…`), and it stays so until the user agrees to the changes and to the retest at its quote. If they agree, the hashes of the fifth text are added here before the first call, and the bars below stand as written.

**The draft** is in `skill/creativity-booster-workspace/draft-5/`. It was built from the fourth frozen text by a program that makes each change once and stops if the text it expects is not there.

**The changes**

1. **The draft step comes first on a scored request.** A new short section near the top: when a program, a test or a number will judge the answer, the first action is to start three draft writers, whether or not a level is named. Two things cancel it: the user named level 1 or 2, or gave the answer to beat and the check can be run in the session. Aimed at bar 2 of the last retest (Sonnet 0 of 5).
2. **The level rule no longer says what models did with no level named.** The sentence "with no level named, models ran level 2" is gone from the instruction, with the other counts in that rule.
3. **The step may not be skipped when no level was named.** The line under level 3 said a user who asks for level 3 or 4 has accepted the extra calls. It now says so of any user who asks for a more original answer on a scored task.
4. **A line for the user when no draft writer was started** on a scored request and neither cancelling condition applied: `For more: ask for level 3 by name, or raise the thinking effort.`
5. **Effort advice corrected.** Raise to `high`. `xhigh` only on a short task, not for long construction work on either model. Declined long calls are given for both models. The one-or-the-other rule is stated as tested on Sonnet and untested on Opus.
6. **Statements of results moved out of the instructions** into a new file, `references/evidence.md`, and brought up to date with the fourth retest. `SKILL.md` keeps a short section that points to it. The table's "up to 3" extra calls is now "3 for the drafts".

The description, which decides when the skill starts, is unchanged. `references/texts.md` is unchanged. `SKILL.md` goes from about 6,000 words to about 4,550.

**The proposed retest: 72 calls**

| Part | Calls | What is sent |
|---|---|---|
| Level not named, scored (`fz5unnamed`) | 16 | The two bound tasks, 4 calls each per model, skill installed, the request followed by the sentence that asks for more original bounds |
| Control at the same time (`fz5control`) | 16 | The same requests with the same sentence, skills switched off, 4 calls each per model |
| Sonnet, plain at effort `high` (`fz5high`) | 8 | The same requests with the same sentence, skills switched off, `--effort high`, 4 calls each |
| Level named (`fz5scored`) | 8 | Sonnet at level 3 and Opus at level 4, 2 calls on each task |
| Open requests (`fz5open`) | 24 | The three open requests with the sentence that asks for more original answers, 2 calls each per model, once with the skill installed and once with skills switched off |

- **Setup:** as before. `claude -p` on the subscription, the skill installed byte for byte as frozen, the runner checks the hash. No shell (see below).
- **Cost caps on a call:** none on Sonnet, and on Opus $5 on a bound task and $1.20 on an open request, as in the last retest.
- **Order:** the level-not-named part and its control first, then effort `high`, the named levels, the open requests. The first effort `high` call is read for its cost before the other seven are made, since that kind of call has not been priced in this setup.
- **A call with no usable reply is run again once.** A call the safety check declines counts as not original and is not run again.
- **Likely cost: $25 to $40, cap $45.** From the last retest's medians: 12 Opus calls with the skill on a bound task at about $1.45 to $1.49 each (the dearest so far was $2.58), 12 Sonnet ones at about $0.18, and the rest under $0.60 a call.

**What counts as support.** Five bars and no significance test.

1. **The skill is called** with no level named: in at least 7 of the 8 bound-task calls and 5 of the 6 open-request calls on each model.
2. **With no level named, the drafts are fetched on a scored task:** three or more draft writers are started in at least 6 of the 8 bound-task calls on each model, counted over all 8 calls. On the fourth text this was Sonnet 0 of 6 and Opus 5 of 6. This is the bar changes 1 to 3 are aimed at.
3. **The draft step stays off the open requests it is not meant for:** on the two open requests where the text's default is level 2 (`uses` and `gifts`), a draft writer is started in at most 1 of the 8 calls with the skill, over both models. On the fourth text this was 0 of 12.
4. **On Opus the skill, with no level named, beats the control run at the same time:** original replies, with rounding removed, in at least 4 more of its 8 calls than of the control's 8.
5. **The named levels still work:** Sonnet at level 3 starts three or more draft writers in at least 3 of its 4 calls, and Opus at level 4 gives an original reply in at least 3 of its 4.

Reported with no bar:

- **Sonnet's original replies** with the skill, in the control and at effort `high`, side by side. The text says that on Sonnet more thinking is the stronger lever. This is the first time that statement is run as installed, and it is described, not tested: the research gives no reason to expect the skill to win.
- **The line "For more"** in replies where no draft writer was started. The bound tasks ask for a fixed reply format, where the text tells the model to leave its closing lines out, so the line may not appear even when the instruction is followed.
- **The open requests:** share of items also in plain replies, with the skill and without it; whether each reply keeps to the limits the request states; answers repeated across the two runs.
- **As before:** the level in the closing line, draft writers given the request word for word, subagents asked to write or run a program, claims true, calls declined, cost and time.

A bar that is not met is reported as a fault in the text. What follows is the user's decision.

**Limits, known in advance.**

- **Four calls per cell, two tasks, both bounds.** The bars are set by the person who made the changes, after seeing four earlier runs.
- **Still no shell.** Two reviewers put a shell first. It is left out here for the two project rules given at the top of this file: model output is not run as code on this machine, and a `claude -p` started by the model would spend outside the call's cap. A run with a shell needs the user to change those rules, and a priced pilot first. It is not in this quote.
- **No effort arm on Opus.** A plain request at effort `high` on Opus is not run (unpriced in this setup, about $10 more by a guess). So bar 4 compares the skill with a plain request at default effort, not with thinking longer.
- **The advice on effort is run only as a separate arm.** Nothing here makes the skill itself raise an effort setting, and nothing makes a level 4 call be declined.
- **"Original" is scored against the confirming batch's plain replies,** made outside Claude Code. The control run at the same time is scored the same way, which is what bar 4 uses.
