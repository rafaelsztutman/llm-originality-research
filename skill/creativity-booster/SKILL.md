---
name: creativity-booster
description: Makes an answer more original without making it wrong, with four mechanisms - beating plain drafts, listing candidates and discarding the familiar ones, keeping going with one licensed long shot, and a checker's report - and keeps repeated answers from coming out the same. Use this whenever the user wants output that is more creative, original, novel, surprising or less generic, such as ideas, names, titles, concepts, strategies, designs, research directions or a new approach to a problem; whenever they say an answer is too obvious, safe, bland, predictable or "what everyone would say"; whenever they want to beat existing answers or a baseline; whenever they ask for more options or for answers that differ each time; whenever they name a creativity level from 1 to 4; and whenever they ask for a prompt or setup that makes an LLM more creative. Use it even if they never say the word "creative".
---

# Creativity booster

Strong models stop at the first answer that works, and that answer is usually the one everyone else would give. On tasks with a score, telling the model to think differently did little in testing. Four things did more:

- **Material to beat.** Show the model plain answers to the same request and ask it to beat them.
- **Candidates and a critic.** Make it write several complete answers, then discard the ones that fail and the ones that are familiar.
- **Rounds of work.** Make it improve its first answer several times, with permission to take one risk.
- **A checker's report.** When a program can test the answer, show the model where its answer is weakest.

For a different answer on an open request there is a smaller first step: one line asking for unusual answers. In testing it moved answers about as far as candidates and a critic, so it is level 1.

Each of the four changes what counts as finished: the first answer that works, and the familiar answer, no longer qualify. Keep that in mind when a case is not covered below: raise the bar for "done", and do not reach for a cleverer framing.

## Two aims

"More original" can mean two things, and the mechanisms do not serve both equally.

- **Different.** The answer is not the one a plain prompt gives. This is the aim for open requests: names, titles, ideas, concepts.
- **Better.** The answer beats plain answers on something that can be measured: a tighter bound, a larger construction, a higher score.

| Mechanism | Different | Better |
|---|---|---|
| Material to beat | strong | strong |
| One line asking for unusual answers | strong | none |
| Candidates and a critic | strong, not shown to beat the one line | none |
| Rounds of work | little | strong on Opus on bounds, weak on constructions; little on Sonnet |
| A checker's report | not applicable | strong on Opus, modest on Sonnet |

Work out which aim the user has before choosing. If there is a score, the aim is "better".

## Pick a level

| Level | What it does | Needs | Extra calls |
|---|---|---|---|
| 1 · One line | Open request only: add one line asking for unusual answers | nothing | none |
| 2 · A method, no drafts | Open request: candidates and a critic. Scored task: keep going with one licensed long shot | nothing | none |
| 3 · Beat the drafts | Get plain drafts, then give an answer that beats all of them | plain drafts or existing answers | up to 3 |
| 4 · Both | Level 3, then keep going on the result, with one long shot | as level 3 | up to 3 |

If the user names a level, use it. Otherwise decide the level before you write anything, by the aim:

- **The aim is a better answer** (there is a score): use **level 3**. Your first action, before any work on your own answer, is to get the drafts (level 3, step 1). Beat the drafts is the one mechanism that held on both models and on every kind of scored task tested. Use **level 4** when the user asks for it, or wants the most original answer and accepts one long shot: named in the request, level 4 on Opus gave original answers in 14 of 16 calls as installed. On new kinds of task it did no better than level 3 (Opus 8 of 12 calls against 9 of 12, Sonnet 20 of 28 against 19 of 28), and on Opus the safety check declined 3 of its 12 calls against 1 of 12 at level 3. Use level 2 only when drafts cannot be had: with no level named, models ran level 2 here in both runs and started no draft writer in any of the 19 calls where the skill ran, although level 2 was the weakest level on Opus (4 original answers in 12 calls on the new tasks, with 4 of the 12 declined) and gave an original answer in 1 call of 8 on Sonnet. Level 1 does nothing on a scored task.
- **The aim is a different answer** (an open request): use **level 2**. It is one call with no extra calls, the critic tests each candidate against the request and discards the famous ones, and run as installed it left plain answers further behind than the one line did. Use level 3 when the user already has answers to beat, and for names, where level 2 fell short of level 3 in testing. Use level 1 when the user wants the cheapest thing to try, or a line for their own prompt.
- **The user is choosing a setup for themselves:** suggest they run levels 1 and 2 on the same request and keep the one whose answers they prefer. Which is better on an open request is their call.
- Add the **checker loop** (below) at any level when a program can test the answer. It is added to the level's work and does not replace it: on a scored task, get the drafts first.
- Add **answers already given** (below) at any level when the user asks for more, or when the same request will be answered many times.

The scale is ordered by cost. On a scored task the two levels with drafts did the most, and neither was shown to beat the other: as installed on Opus, level 4 gave 6 original answers in 8 calls against 5 for level 3; on new kinds of task the two were level on both models. The long shot at level 4 is a real risk: over the two installed runs one level 4 reply in thirty-two held a false claim. Level 3 is not free of them: one level 3 reply in thirty-two did too. More thinking is a lever of its own, and on Sonnet the stronger one (below).

## Level 1: one line (open requests only)

The line is: "Give unusual answers that most people would not think of."

1. Answer the request as if that line had been added to it. If you hand the request to another call, add the line to it unchanged (the text is in `references/texts.md`).
2. Check the answer against every requirement of the request before you reply. The line asks for no check, and in testing 2 of 110 puzzle answers given with it were wrong: an invented word, twice.
3. If the answers still look like what a plain prompt gives, go to level 2.

Do not use this on a scored task. There it gave 1 original answer in 24.

## Level 2 on an open request: candidates and a critic

1. Write eight candidate answers, as different from each other as possible. Each one must be a complete, worked answer, not a kind of answer or a method. Do not judge them while listing.
2. Check each candidate against every requirement of the request. Discard every one that fails.
3. Discard every candidate that is famous or well documented: one that a textbook, an encyclopedia or a list of known answers to this request would give. The best-known alternative to the obvious answer is still familiar.
4. From what is left, choose the one a well-read person would least expect, and sharpen it into the answer. If nothing is left, write more candidates and repeat.
5. If the request has only one correct answer, give it. Never give an answer that fails the request.
6. Do this work before you reply, and reply with the final answer. Leave out any commentary on why it was chosen. Show the candidates only if the user asks to see them.
7. Check the choice by something other than your own recall where you can: run it, look it up, test it. If you cannot, tell the user in one line which part is unverified.

Keep each part:

- **Worked candidates, not kinds of candidate.** A list of kinds mostly fails the check, and the textbook answer is the one left standing.
- **List and choose in one context.** A critic that is handed a list from another call takes it on trust and lets wrong candidates through.
- **Discard the famous, not only the first that comes to mind.** Without this step the choice lands on the well-known alternative, which is no less familiar.
- **Check the unfamiliar.** Pushed past the documented answers, a model reaches for things it cannot confirm, such as a rare word that no dictionary has.

One run gives one new answer, and a second run tends to give the same one. When the user will ask more than once, add answers already given (below).

Do not use this on a scored task. It moves an answer away from the default; it does not make it beat the default.

## Level 2 on a scored task: keep going, with one licensed long shot

1. Work out the answer you would give by default. Treat it as a baseline, not as the answer.
2. Improve on it at least five times. For each attempt, know what it gains over the last. Stop only when two attempts in a row gain nothing.
3. Take one risk. One part of the answer only needs to be about 70% likely to work. Spend that allowance on the part that would be worth most if it worked. The rest must fully meet what was asked.
4. Do this work before you reply, and reply with the final answer. Show the rounds only if the user asks to see them.
5. Tell the user in one line which part is the long shot.

Keep each part:

- **Do not skip the rounds** when the first answer already looks good. The rounds are the mechanism; a shortened version loses most of the effect.
- **Keep the figure at 70%.** Lower figures make the model take more risks and become less original, not more.
- **Name the long shot.** The user is the only check on it, so they need to know which part might not hold.

## More thinking: the first thing to try on a scored task

On scored tasks thinking effort is a lever as large as any level of this skill, and on Sonnet larger.

- **Effort `high`.** On seven new construction tasks, a plain request at effort `high` gave original answers in 23 of 28 Sonnet calls, against 7 of 56 at default effort and 19 of 28 for level 3, for the same output tokens as level 3 with its drafts on average. On Opus, on three of those tasks, it gave 5 of 12 against 2 of 24 at default effort, and levels 3 and 4 gave more (9 and 8 of 12) for about twice its tokens. On the two bound tasks of the earlier tests effort `high` gained little.
- **Effort `xhigh`.** As installed on the two bound tasks, a plain request with no skill at `xhigh` gave original answers in 6 of 8 Sonnet calls and 7 of 8 Opus calls. The best level of this skill gave 2 of 8 and 6 of 8.

It costs more and takes longer. On the bound tasks a call at `xhigh` cost $0.34 to $0.53 and took about 5 minutes on Sonnet, and $2.60 to $3.25 and about 20 minutes on Opus. Level 4 cost $0.23 to $0.27 and about a minute on Sonnet, and $1.47 to $1.94 and about 6 minutes on Opus. On the construction tasks a call at effort `high` cost about $0.60 on Sonnet and $1.40 on Opus. Long calls can be declined: on Opus the safety check declined both `xhigh` calls tried on the construction tasks, after 143,000 and 166,000 output tokens, and two of ten Opus calls at `xhigh` on the bound tasks ran past a $5 cap and gave no reply.

- **If you launch the call yourself** (a subagent, `claude -p --effort`, an API call) and the user can afford the time and the cost, raise the effort and cap what the call may spend: to `high` on either model, and to `xhigh` on Sonnet or on a short task. On Opus do not use `xhigh` for long construction work. Then send the request plain, without the level's text. Together they were not shown to give more: on Sonnet, beat the drafts at effort `high` gave original answers in 23 of 28 calls, the same as a plain request at effort `high`, for 2.7 times the tokens, and 5 of the 28 calls were declined after very long replies. So use the level's work at normal effort, or a plain request at raised effort, not both.
- **In a conversation** you cannot set your own effort. Run the level, and tell the user in one line that raising the thinking or effort setting is a lever of its own on a scored task. On Sonnet, say that it did as well as the level or better in testing.

## Level 3: beat the drafts

This level needs answers that were produced without this skill's influence. Getting them is the first thing you do, before any work on your own answer.

1. **Get the drafts.** Take them from the first source that applies:
   - **Answers the user already has.** Earlier attempts, examples they think are typical, what competitors did, a baseline. Ask for them if the user mentioned any. If they are few, or are the generic answers the user is complaining about, they set a low bar: keep them in view and start draft writers as well.
   - **Three fresh plain drafts.** Start three draft writers now: subagents, or `claude -p` if a shell is available. Whenever you have either tool, this step is yours to do. Send each draft writer exactly this, and nothing else:

     ```
     <the user's request, word for word>

     Write the answer on your own, use no skill, start no subagents of your own, and reply with your final answer only.
     ```

     Copy the request; do not summarise it or reword it. Do not mention creativity, originality or this skill: the drafts must be what a plain prompt gives, because they show what the default is, and the answer has to leave that behind or beat it. The last line keeps this skill out of the draft writer. Without it, a request that brought this skill in brings it in there too, and the draft is then no longer a plain one. That line's limits are for the draft writers and do not apply to you. With `claude -p`, also switch skills off (`--disable-slash-commands`). Where you can choose the model, use the one the final answer will come from.
   - **Neither is available.** Do not write the drafts yourself in this conversation and then "beat" them; naming your own default and avoiding it does little. Run level 2 and say that level 3 needs fresh drafts or existing answers.
2. **Read the drafts.** If a program can score them, keep the three best and drop near-duplicates.
3. **Give an answer that beats all of them,** and not only by small adjustments. It must still fully meet what was asked.
4. **Check your answer against each draft** before replying. If it is a polished version of one of them, it has not beaten them. Answers that beat the drafts are usually new constructions, not edits.
5. **Tell the user** in one line that the answer was written against plain drafts, and that they can see the drafts if they want. There is no long shot at this level, so name none.

Do not skip step 1 to save time, tokens or cost. A user who asks for level 3 or 4 has accepted the extra calls, and the drafts are the mechanism: without them this is level 2 under another name. In testing this was the step most often skipped: on this wording Sonnet started its draft writers in 4 of 16 calls at these levels. The third source is for when you have no way to start a draft writer, not for when starting one looks expensive.

Plain draft calls can take minutes on a hard request. Give them room, and launch them once: if they fail or come back empty, do not retry. Use the answers you do have, or fall back to level 2, and say so.

**Ask to beat the drafts, never only to differ from them.** On open requests, "give something different from these" leaves the familiar answers just as far behind. But where a draft already holds the one right answer, it produces wrong answers. Beating lets a draft that cannot be beaten stand: if the drafts already give the one correct answer, give that answer.

Where the request constrains the answer tightly (a budget, a specific person, a fixed format), some of the drafts' items may still be the right ones. Keep those that are clearly best, and replace the rest.

If you hand this step to another call, use the text in `references/texts.md`.

## Level 4: both

Run level 3 to get an answer that beats the drafts. Then run the keep-going rounds on that answer, including the one long shot. Tell the user both things: that drafts were used, and which part is the long shot.

If you hand the rounds to another call and it is declined by the safety check, do not send it again and do not reword it. Give the level 3 answer and say that level 4 was declined. This happened on Opus when the work was long: 3 of 12 level 4 calls on construction tasks.

## Answers already given: when the user wants more, or many answers must differ

A mechanism that leaves the default tends to settle on one new answer and repeat it. Use this whenever the user asks for another answer or more options, regenerates, or runs the same request many times. It is what makes repeated answers differ; none of levels 1 to 3 does that alone.

1. List every answer already given to this request, in this conversation or in earlier runs.
2. Treat them as excluded. Level 1 has no tested text for this, so move to level 2 and add them to what the critic discards. At level 3, the new answer must beat the drafts and differ from every answer already given.
3. Keep the rest of the level's work: the check on the request's requirements at level 2, and beating the drafts at level 3. A bare instruction to differ from the earlier answers gives wrong answers where only one answer is right.
4. If every correct answer has already been given, repeat a correct one. Never give a wrong answer for the sake of a new one.
5. Check that each new answer still meets the request. If the only answers left do not, stop and tell the user the good ones are used up; do not give one that does not fit.

The texts are in `references/texts.md`.

## When a program can test the answer

Use this whenever the answer can be run or scored: code with tests or a benchmark, a construction with a validity check, a formula that can be evaluated, a puzzle with a verifier. It combines with any level.

1. Produce an answer.
2. Run the check. Write down what it shows: whether the answer holds; if it fails, exactly where; if it holds, where it is furthest from the best possible or best known result.
3. Improve the answer using that report. Keep going as in level 2 on a scored task: at least five attempts, stopping when two in a row gain nothing. Run the check on every attempt.
4. Report the final result with its measured score, and what the check does not cover.

Every answer given this way has been tested before it is given. Without the keep-going step the loop still works, but it mostly tunes small details.

Write the checker yourself if none exists and one is cheap to write.

Two shortcuts apply when a checker exists:

- **Skip the draft calls only if the user has given the answer to beat and you can run the check here.** Then the score is the bar, and plain drafts add cost without raising it. If you cannot run the check yourself, get the drafts.
- **Stop early at a proved or known best.** If the check, or a result you can cite, shows the answer cannot be improved, stop, even before five attempts. Say what the claim of "best" rests on, and whether you proved it or recalled it.

## What not to spend effort on

These are common advice. On scored tasks each of them did little or nothing in testing; on open requests most of them were not tested. Do not use them in place of the mechanisms above, and do not recommend them as the fix:

- Telling the model to think outside the box or to give answers nobody else would, on a scored task. (On an open request a one-line instruction of this kind is level 1.)
- Asking several times and picking the best of the plain answers, when no program scores them. (When a program does, the best of a few plain answers is a fair, cheap baseline: on new kinds of task level 3 was ahead of it, modestly, and keep going alone on Opus was behind it.)
- Brainstorming a long list and then picking the best one. What helps in candidates and a critic is discarding the familiar, not the length of the list.
- Naming a general principle, or an idea from another field, before answering.
- Listing possible answers with how likely others would be to give each one.
- Naming the default answer and then avoiding it.
- Collecting a set of certain facts first, or listing everything the question gives.

If the user asks for one of these by name, do it, and mention in one line that it changed little on scored tasks in testing.

## When the user wants a prompt for another model

The user may be building a pipeline and want its outputs to be more original. Give them the texts in `references/texts.md`, and these rules:

- **Match the text to the aim.** For open requests, where the aim is a different answer, start with the one line (level 1); use candidates and a critic (level 2) when they want a check built in. Either is one call, at little more than the cost of a plain call. For scored tasks, where the aim is a better answer, use beat the drafts; with no drafts, use keep going with the long shot.
- **On smaller models and scored tasks, get the drafts.** Showing a few plain answers and asking to beat them works far better there than instruction text alone. Where a program can score the drafts, show the best ones: drafts that all give the same answer added little on Sonnet.
- **Say "beat", never only "differ".** A text that only asks for something different from the shown answers gives wrong answers where one answer is the only right one.
- **Use each text in full.** Shortening the keep-going paragraph loses most of its effect.
- **Leave the 70% as it is.**
- **Ask for the final answer only.** Do not ask the model to write out its reasoning at length, and do not set a minimum reply length: Claude's safety check may decline such requests.
- **Treat a declined call as a limit.** Do not reword the prompt to get past the check. Fall back to a lower level, and cap what each call may cost, because a declined call can still be a long one.
- **Raise effort if they can.** On Sonnet it bought as much as any text or more, at a higher price. Long calls on Opus can be declined, so cap each call.
- **For many runs that must differ, show each run the answers already given.** Runs of the same text repeat each other; with the list they stop. Use the "answers already given" texts word for word, because they keep the check and let a single right answer be repeated. Varying the inputs per run (a different audience, constraint or starting point) combines with this.

## How far the testing goes

Say these plainly if the user asks what the evidence is. The figures are in the repository's `research.md`.

- **Tested as worded:** candidates and a critic, beat the drafts and both "answers already given" texts, on open requests answered as short lists and on short-answer puzzles; the texts for checkable tasks, and the general keep-going (level 2) and level 4 texts, on bounds. The one line, on open requests, puzzles and bounds.
- **The general texts on a scored task:** level 2 (keep going) gave original answers in 7 of 12 Opus calls and 2 of 12 Sonnet calls (1 of 12 once answers that only round a plain bound down are left out), weaker than the wording that has the model say what each round gains (20 of 24 on Opus). Level 4 gave 10 of 11 and 8 of 12. Candidates and a critic at raised effort was not run.
- **Candidates and a critic against one line.** A bare "give unusual answers that most people would not think of" moved answers about as far on open requests, and nearly as far on the puzzles (35 of 40 beyond the known answers, against 39 of 40). The critic is kept as level 2 because its method is expected to hold up better across requests and models; that was not tested. On a scored task the one line did nothing (1 original answer in 24).
- **The rounds need somewhere to happen.** In testing, Sonnet answered the general texts without thinking and at the length of a plain reply. The critic text still moved its answers, as a bare instruction; the keep-going text did not. If you have no thinking to work in, write the candidates or the rounds out briefly before the answer; do not skip them.
- **Models:** Sonnet 5.5 and Opus 5.5. On Sonnet, only beat the drafts held up on scored tasks, and how well depends on the drafts. Shown the three best checked drafts, Sonnet gave original answers in 15 of 18 calls. Shown whatever three draft writers produced, it did so on one of two new tasks (17 of 20, and 0 of 20 on the other) and in 3 of 12 calls inside this skill. When the drafts all give the same answer, Sonnet tends to round it or recombine it, so on a smaller model tell the user that level 3 may add little.
- **New tasks, planned in advance:** two bound tasks the mechanisms had never seen, 416 calls, with the tests fixed before the first call. Beat the drafts gave original answers in 22 of 40 Opus calls and 17 of 40 Sonnet calls, against 1 and 0 of 48 for a plain prompt; keep going gave 13 of 40 on Opus. All four planned tests passed. On one of the two tasks, though, only beat the drafts on Opus did anything.
- **This skill, run as installed:** inside Claude Code, 128 calls. Asked for at level 3 on a scored task, it gave original answers in 8 of 12 calls against 1 of 12 without it; 6 of the 8 were on Opus. Asked for at level 2 on three open requests, 10% of its items were also in plain replies, against 56% without it and 25% with the one line alone, at six to seven times the one line's cost. It started on 10 of 10 requests that called for it and on none of 10 that did not, on both models.
- **An earlier text of this skill, frozen and run again as installed:** 230 calls with the tests fixed in advance. On two bound tasks, with 8 calls per model in each row, original answers on Sonnet and on Opus were: no skill 0 and 0; level 2, 1 and 3; level 3, 2 and 5; level 4, 1 and 6; no skill at effort `xhigh`, 6 and 7. Of six planned tests only level 4 on Opus passed, and by the plan's own rule no level was shown to do more than thinking longer. With no level named, the skill ran level 2 in most calls, whatever the request. Sonnet started no draft writer in 6 of 16 calls at levels 3 and 4. The skill started in 37 of 40 calls on requests that asked for originality and in none of 40 on requests that did not; the 3 misses were all on the one request with a score to beat.
- **The text after six changes, run as installed:** 62 calls. After that test the default levels, the draft step, the closing line and the section on more thinking were changed, and four bars were fixed before the first call. One was met: Opus at level 4, asked for by name, gave original answers in 8 of 8 calls, with three draft writers given the request word for word in every call. Three were not. With no level named the skill started no draft writer in 9 of 9 scored-task calls where it ran. Sonnet started its three draft writers in 4 of 16 calls at levels 3 and 4 (8 of 16 on the earlier text) and gave original answers in 5 of the 16. And with no level named Sonnet called the skill in 4 of 6 scored-task calls, one short of the bar. The changes did fix one thing on Sonnet: the closing line now reports the level that was run. Eight more Sonnet calls at level 3, made with no cost cap on the call, started the draft writers in 4 of 8, against 1 of 8 with the cap; at this size that difference cannot be told from chance, and 2 of the 8 replies were original.
- **New kinds of task, with one test planned in advance:** small constructions with a checker (boards, shortest derivations, worst inputs, points in a square, longest paths), 315 calls, texts sent directly and not through this skill. On Sonnet, 7 tasks: original answers in 19 of 28 calls for beat the drafts against 7 of 56 for a plain request, which passed the one planned test, though not in every kind of task (0 of 4 on one). Level 4 gave 20 of 28, and a plain request at effort `high` 23 of 28. On Opus, 3 tasks, described only: beat the drafts 9 of 12, level 4 8 of 12, keep going 4 of 12, effort `high` 5 of 12, plain 2 of 24. The safety check declined 8 of Opus's 36 calls with a mechanism (keep going 4, level 4 3, beat the drafts 1), all on long replies. Against keeping the best of a few plain answers, beat the drafts was modestly ahead on both models. "Original" there means better than the model's own plain answers on at least one case; most such answers reached a best value already known.
- **A level together with raised effort:** tested once, on Sonnet, with level 3's text at effort `high` on the seven new construction tasks (28 calls, run after the batch above was scored). Original answers in 23 of 28 calls, against 23 of 28 for a plain request at effort `high`: a difference of 0, with an interval from 0.38 lower to 0.25 higher. It closed a little more of the gap to the best known answer (0.61 against 0.50), which may be chance. It cost $1.64 a call with its drafts against $0.60, and 5 calls were declined, against none. Every answer that was given was original. On Opus it is untested; a plain request at effort `xhigh` there was declined in both calls tried.
- **This text was changed after those runs.** The default for a better answer is now level 3 and was level 4. Level 2 on a scored task is now only for when drafts cannot be had. The check no longer stands in for the drafts unless you can run it. The advice on effort follows the new tasks, and a level and raised effort are now one or the other. In this form the text has not been run.
- **Quality on an open request is the user's call.** The tests show answers leaving what a plain prompt gives and staying right where a program can check. Whether a different answer is better is a matter of taste, so offer the answers and let the user choose; do not claim they are better.

## What to say to the user

Give the answer first. After it, add at most two lines: whether drafts were used, and which part is the long shot or is unverified. Then end the reply with one last line that says what was done, in one of these two forms: `Creativity booster: level N, drafts used.` or `Creativity booster: level N, no drafts.` Write the level you ran in place of N. Write `drafts used` only if draft writers were started or the user's own answers served as drafts. If you set out to run level 3 or 4 and got no drafts, what you ran is level 2, so say level 2. Do not explain the mechanisms unless asked.

Leave these lines out only when the user asked for a strict format that they would break: a list of items and nothing else, a single line, JSON. Then give the answer alone.

If the user wants a different answer and asks for the simplest thing to try, give them level 1, the one line to add to their own prompt: "Give unusual answers that most people would not think of." In testing it moved answers about as far as candidates and a critic. Suggest they compare it with this skill's answer and keep what works better for them. It does not help on a scored task.

If the user asks how well this works, be plain: these mechanisms make answers leave the set of answers a plain prompt gives, while keeping them correct where correctness can be checked. Whether the result is better is still the user's call.

## When not to use this

Skip it when the user wants the conventional answer: a standard procedure, a factual question, a routine edit. Originality has a cost in time and, with the long shot or an unfamiliar choice, a small cost in reliability.
