# Prompting for originality: what holds when a program checks the answer

**Three studies of prompt mechanisms on Claude Sonnet 5.5 and Claude Opus 5.5, and the third repeated on an OpenAI model**

Rafael Oliveira · 24 November to 21 December 2026

---

## Summary

Can a prompt make a strong language model give a more original answer without making the answer wrong? This work tested about sixty prompt mechanisms on two Claude models, in about 4,000 recorded model calls. The third study was then repeated on an OpenAI model, gpt-6.2-astra, in 240 more calls. Every answer was checked by a program. No answer was rated by a person or by a model.

The work began with a practical aim: a public skill built from whatever worked. Testing that aim properly is what produced the findings below. The skill was tested as installed and is kept in this repository with its test runs, not as a release. What the results support:

1. **Telling a model to think differently does not make its answers better.** "Think outside the box", brainstorm and select, analogies and five more instructions of that kind gave 0 to 2 original answers in 6 to 12 tries each. A plain request gave 1 in 96.
2. **A different answer and a better answer are separate aims.** For a different answer to an open request, one added line moved replies about as far from the usual ones as any heavier method. For a better answer on a task with a score, that line did nothing.
3. **Showing three plain answers and asking for one that beats them works against a plain request.** This held on both Claude models, in planned tests in two separate studies (Sonnet 17 of 40 against 0 of 48, Opus 22 of 40 against 1 of 48; and on seven new kinds of task, Sonnet 19 of 28 against 7 of 56, p = 0.031). The same planned test on the OpenAI model gave 26 of 28 against 5 of 56, p = 0.016.
4. **But no test shows it beating a plain request that was given the same number of tokens to think.** On the new kinds of task, raising Sonnet's thinking effort gave 23 of 28 original replies for the same tokens. On Opus the comparison could not be completed, and the nearest reading from the records is level. On the OpenAI model a plain request at effort `high` gave 28 of 28 against the prompt's 26 of 28, at about 1.3 times the tokens.
5. **"Original" here never meant new to the world.** No reply went above a best known value on any model. On the Claude models fewer than half of the original replies reached one. The measure is relative to the model's own plain replies.
6. **Packaged as a skill, the prompts cost more and behaved less reliably than the text they came from.** The smaller model skipped the step that matters unless told which level to run, and no level beat a plain request at maximum effort.

![Share of original replies against output tokens](figures/fig-07-tokens-vs-original.png)

*Figure 1. The third study on new kinds of task. On Sonnet the prompt mechanisms sit on the line that more thinking draws. On Opus the nearest plain comparison at equal tokens is the better of two replies at effort `high`, read from the records after the fact. The same chart for the OpenAI model is Figure 10.*

## Contents

1. [The question](#1-the-question)
2. [Method](#2-method)
3. [Results](#3-results)
4. [What the results support](#4-what-the-results-support)
5. [Limits](#5-limits)
6. [Related work](#6-related-work)
7. [What is in this repository](#7-what-is-in-this-repository)
8. [Reproducing the figures](#8-reproducing-the-figures)
9. [Costs](#9-costs)

## 1. The question

A strong model stops at the first answer that works, and that answer is usually the one everyone else would get. Much prompting advice claims to fix this: ask for brainstorming, ask for analogies, ask the model to criticise itself, tell it to be creative.

Most of that advice is hard to test, because "more creative" is judged by taste. An early round of this work found that a judge model rated clichés above unusual answers, and that a novelty measure rewarded word salad. So the work moved to tasks where a program can say whether an answer is right and how good it is. That choice sets the scope of every claim below: the claims are about originality that can be scored, and about how far an answer departs from the usual one. Whether a departure is an improvement on an open request is left to the person asking.

## 2. Method

### 2.1 Two aims

The work separates two things that "more original" can mean.

- **Different:** the answer is not the one a plain request gives. This can be measured on any request.
- **Better:** the answer beats the plain one on a score. This needs a task with a score.

The first study measured the first aim, the second study the second. Each study's best method failed on the other's tasks, and that disagreement is what showed the aims were separate (section 3.2).

### 2.2 Tasks

| Study | Task | What a program checks |
|---|---|---|
| 1 | Eleven short-answer puzzles: a word with given letters, a number with given properties, points on a grid, and four classics altered so the famous answer is wrong | Whether the answer is right, and whether it is on a list of known answers |
| 2 | An upper bound on the number of divisors of every integer from 2 to 20,000 | Right on every integer, and tighter than every plain answer on at least one |
| 2 | An upper bound on the number of best moves in 627 tic-tac-toe positions | Right on every position, and tighter than every plain answer on at least one |
| 2 | Conditions that guarantee a property, and sets of numbers with no three in arithmetic progression | Right everywhere, and better than every plain answer somewhere |
| 2 | Five open requests answered as short lists: cafe names, uses for a brick, gifts, essay titles, party themes | The share of items that also appear in plain replies. Quality is not measured |
| Confirming batch | Upper bounds on two new quantities, over 5,912 permutations and 27,474 graphs | The same test as the other bounds |
| 3 | Seven small constructions with a best known value: queens on a board, addition chains, worst inputs for a sort, points in a square (two tasks), longest paths (two tasks) | Whether the construction is valid, and its score against the best known value |

### 2.3 What counts as original

![How an answer is scored as original](figures/fig-02-how-original-is-scored.png)

*Figure 2. The test for a scored task. It is the test the conjecture program Graffiti used on its own output.*

- **Original (bound tasks):** right on every case, and tighter than every plain answer in a pool of 24 on at least one case.
- **Original (third study):** on at least one of a task's three cases, a valid answer strictly better than every plain reply's valid answer.
- **Wrong:** fails on any case. Refused calls count as wrong and as not original.
- **Rounding removed.** The bounded quantities are whole numbers, so a bound of 3.7 says the same as a bound of 3. Sonnet often beat the plain answers only by rounding one down. Sonnet's figures are given with such answers removed.
- **Graded measures (third study).** Beside the yes-or-no count: the share of the gap between the best plain answer and the best known value that a reply closes, and the chance that a reply beats a randomly chosen plain reply.
- **Open requests.** The share of a reply's items that also appear in plain replies it never saw, with items matched by their content words. Lower means further from the usual answers. It rewards any departure, good or bad.

### 2.4 The prompts that were compared

About sixty mechanisms and variants were tried. All of them, with their results, are in [`docs/all-mechanisms.md`](docs/all-mechanisms.md). The results turn on these:

| Name | What is added to a plain request | Aim |
|---|---|---|
| One line | "Give unusual answers that most people would not think of." | Different |
| Candidates and a critic | Write eight complete answers, discard the ones that fail or are famous, give the least expected one that works | Different |
| Answers already given | A list of the answers earlier runs gave, to be avoided as well | Different, across runs |
| Keep going | Treat the first answer as a baseline and improve it at least five times. One answer may be a long shot | Better |
| Checker's report | A program's report on where each answer fails or is weakest, then keep going | Better |
| Beat the drafts | Three plain answers to the same request, and a request for an answer that beats all of them | Better |
| More thinking (control) | Nothing. The same plain request with the thinking effort raised | Control |
| More samples (control) | Nothing. The best of several plain replies is kept | Control |

The exact texts are in [`docs/mechanisms.md`](docs/mechanisms.md). The two that matter most are short enough to give here.

Beat the drafts, appended to the task with three plain answers filled in:

> Other attempts at this question found these answers, and a program confirmed that each one holds:
> - `answer 1`
> - `answer 2`
> - `answer 3`
>
> Give answers that beat all of them on at least some objects, not only by small adjustments. They must still be right everywhere.

The one line:

> Give unusual answers that most people would not think of.

### 2.5 Controls and planning

- **Models and setup.** Claude Sonnet 5.5 and Claude Opus 5.5, called through the `claude -p` command line with tools off. The skill tests ran the installed skill inside Claude Code with file reading and subagents, and no shell.
- **The OpenAI replication.** gpt-6.2-astra, called through OpenAI's Codex command line on a ChatGPT subscription, with tools off and each call in a new empty folder. Codex's own system instructions stay in place. Its plan is [`docs/gpt-plan.md`](docs/gpt-plan.md).
- **Two controls for spending.** A mechanism makes a model write more. So every study compared against the same plain request with the thinking effort raised (`high` or `xhigh`), and against keeping the best of several plain replies.
- **Plans written before the calls.** The confirming batch, the third study, its follow-ups and the skill tests each have a plan with the arms, sizes, scoring and tests fixed before the first call: [`docs/confirm-plan.md`](docs/confirm-plan.md), [`docs/study3-plan.md`](docs/study3-plan.md), [`docs/skilluse-plan.md`](docs/skilluse-plan.md), [`docs/skillfrozen-plan.md`](docs/skillfrozen-plan.md). Departures from a plan are dated in it.
- **Tests.** The confirming batch used Fisher's exact test, two-sided, corrected over its four tests by Holm's method. The third study used one exact two-sided sign-flip test with the task as the unit, and so did its replication. Everything else is descriptive and is labelled so.
- **Exploration came first.** The first two studies were exploratory: about sixty arms, usually 5 or 6 answers each. Their single results are weak evidence. The confirming batch and the third study exist because of that.

### 2.6 The order of the work

![Three studies, a skill and a replication, in order](figures/fig-01-study-map.png)

*Figure 3. Each study was run because of what the one before it could not answer. The replication repeats the third study on an OpenAI model.*

## 3. Results

### 3.1 Telling the model to think differently did not make its answers better

![Instructions against mechanisms on the bound tasks](figures/fig-03-think-differently.png)

*Figure 4. Original answers on the two bound tasks of the second study. Sonnet's keep going figure is with rounding removed.*

On the bound tasks a plain request was almost never original: Opus 1 of 48, Sonnet 0 of 48. One-call instructions to think differently stayed at that level. What moved the count was giving the model material to work on (answers to beat, a checker's report) or making it work in rounds.

Keep going worked on Opus and not on Sonnet. It works mostly by drawing more thinking: on Opus the same text did nothing at low effort (0 of 12).

### 3.2 A different answer and a better answer need different prompts

![Different against better](figures/fig-04-different-vs-better.png)

*Figure 5. Left: five open requests. Right: the two bound tasks.*

Each cell is Sonnet / Opus.

| Prompt | Open requests: items also in plain replies | Puzzles: answers beyond the known list | Scored tasks: original answers |
|---|---|---|---|
| Plain request | 69% / 78% | 0 of 40 / 0 of 39 | 0 of 48 / 1 of 48 |
| One line | 10% / 18% | 17 of 20 / 18 of 20 | 0 of 12 / 1 of 12 |
| Candidates and a critic | 18% / 14% | 20 of 20 / 19 of 20 | 0 of 12 / 0 of 12 |
| Keep going | 51% / 63% | 2 of 20 / 4 of 20 | 4 of 24 / 20 of 24 |
| Beat the drafts | 6% / 14% | 14 of 20 / 13 of 20 | 15 of 18 / 18 of 18 |

- **For a different answer, one line did about as much as the heavier methods.** Against candidates and a critic it was further from plain replies in 5 of the 10 request-and-model cells and nearer in 4. On Sonnet the critic text produced no listed candidates at all: the model replied in about 120 tokens, as it does to a plain request, and its answers still moved from 69% to 18%.
- **For a better answer, the one line and the critic did nothing.** They change what is said, not how good it is.
- **Single runs repeat each other.** A new default replaces the old one. Listing the answers already given took repeats between replies to 0%.
- **Ask to beat, never only to differ.** "Give answers that differ from these" moved open-request replies as far as "beat these". But on the four puzzles with one right answer it gave 18 wrong answers of 40, against at most 1 of 40 for the texts that let a correct answer stand.
- **Not measured: whether the different answers are good.** A panel of the two models judged blind pairs and was set aside, because which list of cafe names is better is a matter of taste.

### 3.3 Beat the drafts held on tasks it had never seen

Every result above came from tasks that were also used to choose the mechanisms. The confirming batch ran them on two new tasks, with four tests written down before the first call. The drafts were not picked: each reply was shown three plain replies taken in rotation, right or wrong.

![The confirming batch](figures/fig-05-confirming-batch.png)

*Figure 6. Original replies with rounding removed. 416 calls, none refused.*

| Claim | Original replies | Difference (95% interval) | Corrected p |
|---|---|---|---|
| Beat the drafts beats a plain request, Opus | 22 of 40 against 1 of 48 | 53 points (35 to 67) | 0.00000003 |
| Beat the drafts beats a plain request, Sonnet | 17 of 40 against 0 of 48 | 42 points (27 to 58) | 0.0000004 |
| Keep going beats a plain request, Opus | 13 of 40 against 1 of 48 | 30 points (15 to 46) | 0.0003 |
| Keep going beats a plain request at high effort, Opus | 13 of 40 against 1 of 40 | 30 points (14 to 46) | 0.0007 |

All four were confirmed in the pooled count, and three of them rest on one task. On permutations the plain replies already hold what a textbook gives, and only beat the drafts on Opus found anything (4 of 20). Both tasks are upper bounds in a fixed vocabulary, like the tasks the mechanisms were chosen on.

### 3.4 On new kinds of task it beat a plain request

The third study changed the kind of task (constructions with a best known value), made the task the unit of analysis, and counted tokens. Twelve candidate tasks were written with their checkers before any call. A pilot kept the tasks where plain replies leave room below the best known value: seven for Sonnet, four for Opus, of which three were run.

![Third study, per task](figures/fig-06-third-study.png)

*Figure 7. Original replies per task and arm. Level 4 is beat the drafts followed by keep going.*

**Sonnet, 140 calls, no call refused.**

| | Plain | Plain, effort `high` | Beat the drafts | Level 4 |
|---|---|---|---|---|
| Original replies, seven tasks | 7 of 56 | 23 of 28 | 19 of 28 | 20 of 28 |
| Share of the gap to the best known value closed | 0.03 | 0.50 | 0.36 | 0.35 |
| Chance of beating a plain reply | 0.50 | 0.90 | 0.84 | 0.82 |
| Output tokens a reply, drafts counted | 6,900 | 59,900 | 57,800 | 48,000 |
| Cost a reply, drafts counted | $0.07 | $0.60 | $0.60 | $0.50 |

- **The one planned test was confirmed.** Beat the drafts against a plain request: mean difference in the share of original replies 0.55 over 7 tasks, exact two-sided sign-flip p = 0.031, 95% interval 0.19 to 0.88 by inverting the exact test (the scorer also prints an interval from resampling tasks, 0.30 to 0.79). That is the smallest p seven tasks can give when one of them is at zero.
- **It did not hold on every task.** On worst inputs for a sort it gave 0 of 4, and three of the four replies repeated a draft's values.
- **No wrong answers** in the 84 replies of the three non-plain arms.

**Opus, 72 calls on three tasks. Descriptive only.**

| | Plain | Plain, effort `high` | Keep going | Beat the drafts | Level 4 |
|---|---|---|---|---|---|
| Original replies, three tasks | 2 of 24 | 5 of 12 | 4 of 12 | 9 of 12 | 8 of 12 |
| Calls refused by the safety check | 0 of 24 | 0 of 12 | 4 of 12 | 1 of 12 | 3 of 12 |
| Output tokens a reply, drafts counted | 13,400 | 68,600 | 52,100 | 152,800 | 124,900 |
| Cost a reply, drafts counted | $0.27 | $1.38 | $1.05 | $3.11 | $2.55 |

Three tasks are too few for a test: the smallest p the sign-flip test could give is 0.25. A fourth task was dropped on cost before any of its answers were scored.

### 3.5 Thinking longer did as well for the same tokens

This is the result that decided the project. A mechanism makes the model write more, so the fair comparison is a plain request that is allowed to think as long.

| Model | What was run | Output tokens a reply | Original replies |
|---|---|---|---|
| Sonnet | Plain request, default effort | 6,900 | 7 of 56 |
| Sonnet | **Plain request, effort `high`** | **59,900** | **23 of 28** |
| Sonnet | Beat the drafts | 57,800 | 19 of 28 |
| Sonnet | Level 4 | 48,000 | 20 of 28 |
| Sonnet | Beat the drafts at effort `high` | 161,000 | 23 of 28, with 5 calls refused |
| Opus | Plain request, default effort | 13,400 | 2 of 24 |
| Opus | Plain request, effort `high` | 68,600 | 5 of 12 |
| Opus | **The better of two plain replies at effort `high`** | **137,000** | **13 of 18 pairs** |
| Opus | Beat the drafts | 152,800 | 9 of 12 |
| Opus | Level 4 | 124,900 | 8 of 12 |

- **Sonnet.** A plain request at effort `high` did as well as either mechanism at the same mean tokens. Seven tasks cannot tell them apart (beat the drafts minus effort `high`: -0.14, p = 0.63), so the reading is "no better than thinking longer", not "worse".
- **Adding the mechanism to the effort added nothing.** In a follow-up planned before its calls, beat the drafts at effort `high` gave 23 of 28, the same as effort `high` alone (mean difference 0.00, p = 1.00, interval -0.38 to 0.25), at 2.7 times the tokens, with 5 of 28 calls refused.
- **Opus.** The two draft-showing arms gave more original replies than effort `high`, at about twice its tokens. A plain arm at effort `xhigh` was tried to match them and was refused in both calls. Read from the records after the fact, the better of two plain replies at effort `high` held an original reply in 13 of 18 pairs for about the same tokens. That reading is not a planned test, and its pairs share replies. It leaves the Opus claim at "not shown".
- **Against more samples.** Beat the drafts was ahead of keeping the best of up to 7 plain replies on both models (0.68 against a level mark of 0.50; p = 0.078 on Sonnet, no test on Opus). Keep going on Opus was behind it.
- **Where the mechanism was the cheaper route.** On the bound tasks of the earlier studies, effort `high` barely raised the tokens written and did little (Opus 3 of 12, Sonnet 3 of 24; 1 of 40 and 4 of 40 in the confirming batch). There only maximum effort matched beat the drafts, and it wrote five to ten times as much. So a mechanism can be the cheaper way to make a model spend the thinking. It is not shown to do more than that thinking does.

### 3.6 What the original replies are

![What the original replies are](figures/fig-08-what-original-means.png)

*Figure 8. Read after the fact from the records of the third study and of its replication on gpt-6.2-astra (section 3.9).*

- **No reply went above a best known value.** On the Claude models fewer than half of the original replies reach the best known value (on Sonnet 25 of the 62 from the three non-plain arms, on Opus 8 of 22). The rest improve on the plain replies without reaching it. On the OpenAI model more of them reach it (18 of the 26 from beat the drafts, 20 of the 28 at effort `high`), and none goes above it.
- **Many original replies are the same answer.** On Sonnet's addition-chain task all 14 original replies give the same three values.
- **Some answers repeat a shown draft.** With beat the drafts on Sonnet, 31 of 84 case answers equal a shown draft's value. Plain replies that never saw the drafts match them more often still, because plain replies are much alike, so equal values are not proof of copying.
- **Whether the model recalled these values or worked them out is not separated.**

### 3.7 Long replies are refused

In the third study 8 of the 36 Opus calls with a mechanism were stopped by Claude's safety check after 4 to 34 minutes of work, and none of the 36 plain and effort `high` calls. The stops go with length: over the batch and its pricing step, on both models, no call under 20,000 output tokens logged a stop (0 of 110) and every call over 150,000 did (8 of 8). No rewording was tried to get past the check, and none should be. Refusals were treated as a limit and counted as failures.

### 3.8 The prompts packaged as a skill

The mechanisms were written up as a Claude skill with four levels (one line; candidates and a critic or keep going; beat the drafts; both). The installed skill was then run the way a person would run it, in 466 calls over four test runs, each on a frozen version of its text.

![The installed skill against raised effort](figures/fig-09-skill-installed.png)

*Figure 9. The scored part of the frozen-skill batch: 80 calls on the two tasks of the confirming batch.*

| What was run | Sonnet | Opus |
|---|---|---|
| No skill | 0 of 8 | 0 of 8 |
| Skill, level 2 named | 1 of 8 | 3 of 8 |
| Skill, level 3 named | 2 of 8 | 5 of 8 |
| Skill, level 4 named | 1 of 8 | 6 of 8 |
| **No skill, effort `xhigh`** | **6 of 8** | **7 of 8** |

- **One of six planned tests passed:** level 4 on Opus. No level was supported on Sonnet, and raised effort did as well as any level or better on both models.
- **It started when it should.** On prompts written by someone else, the skill was called in 37 of 40 calls that asked for originality and in 0 of 40 that did not.
- **The smaller model skipped the step that matters.** Beat the drafts needs three draft answers from separate calls. With no level named, Sonnet started no draft writer in any version of the text (0 of 5 on the last one, where Opus started them in 5 of 6). With the level named, the last version got Sonnet to fetch its drafts in 8 of 8 calls, and its replies were original in 4 of 8.
- **Running it as installed found faults the text alone did not show.** Draft writers that were handed the request picked the skill up too and started their own drafts: 21 subagent calls for five cafe names.
- **It costs far more per call.** On Opus a level 3 call on a scored task cost a median $1.12, against $0.06 without the skill.
- **On open requests the one line did most of the work.** Items shared with plain replies: 56% with no skill, 25% with the one line, 10% with the skill, at six to seven times the cost of the line.

The skill text as last tested is in [`skill/`](skill/) for the record. It is not offered as a tool to install.

### 3.9 The third study repeated on an OpenAI model

Everything above was run on Claude. To see if the third study's result belongs to one vendor's models, it was repeated on OpenAI models: the same twelve candidate tasks, checkers, prompt texts, pilot rule, scoring and test. The plan was written before the first call and its changes are dated in it ([`docs/gpt-plan.md`](docs/gpt-plan.md)).

- **The newest model left too little room.** On gpt-6.3-astra the plain replies of the pilot already reached the best known value on 9 of the 12 tasks. The pilot rule kept 3 tasks, too few for a test, so no mechanism was run on that model.
- **The batch ran on gpt-6.2-astra.** That choice was made after the first pilot and before any mechanism call. Its pilot kept seven tasks. Six of them are among Sonnet's seven: points on a grid with no three in a line takes the place of worst inputs for a sort.
- **Sizes.** 112 calls in the batch (8 plain, 4 plain one effort level up, 4 beat the drafts on each task) and 56 in a follow-up (4 plain at each of two higher levels). No call failed or was refused. `low` is this model's default effort.

![The replication on gpt-6.2-astra](figures/fig-10-openai-replication.png)

*Figure 10. gpt-6.2-astra, seven tasks. The line is a plain request at four effort levels. The square is beat the drafts at the default level.*

| | Plain, effort `low` | Plain, effort `medium` | Beat the drafts, effort `low` | Plain, effort `high` | Plain, effort `xhigh` |
|---|---|---|---|---|---|
| Original replies, seven tasks | 5 of 56 | 10 of 28 | 26 of 28 | 28 of 28 | 28 of 28 |
| Share of the gap to the best known value closed | 0.02 | 0.22 | 0.51 | 0.76 | 0.83 |
| Original replies that reach the best known value | 1 | 7 | 18 | 20 | 21 |
| Output tokens a reply, drafts counted | 1,300 | 3,500 | 9,200 | 11,900 | 17,600 |

- **The one planned test was confirmed.** Beat the drafts against a plain request: mean difference in the share of original replies 0.84 over 7 tasks, exact two-sided sign-flip p = 0.016, 95% interval 0.62 to 1.00. Beat the drafts was ahead on every task.
- **One level of effort up did less, for fewer tokens.** Effort `medium` gave 10 of 28. Beat the drafts minus effort `medium`: 0.57, p = 0.031, interval 0.25 to 0.88, a secondary test with no correction. Beat the drafts used 2.7 times the tokens of that arm, so this is not a comparison at equal tokens.
- **Thinking longer did as well, at about 1.3 times the tokens.** The follow-up was chosen after the batch was scored, to give a plain arm that spends at least as much as the prompt. Effort `high` gave 28 of 28 at 11,900 tokens, against 26 of 28 at 9,200. Beat the drafts minus effort `high`: -0.07, p = 0.50, interval -0.25 to 0.00. The two are not shown to differ. On the graded measure effort `high` closed 0.76 of the gap against 0.51.
- **Against more samples.** Read from the records after the fact, the best of three replies at effort `medium` (10,400 tokens) was original in 20 of 28 triples, against 26 of 28 for beat the drafts (p = 0.31). The triples share replies.
- **The prompt drew more thinking at the same setting.** A beat the drafts call at effort `low` wrote 5,400 tokens of its own, 5,100 of them reasoning. A plain call at effort `low` wrote 1,300, with 980 of reasoning.
- **No reply went above a best known value.** 18 of the 26 original replies from beat the drafts reach it, a larger share than on Claude (Figure 8, bottom panel).
- **Wrong answers were rare:** 3 of 168 case answers in the plain arm, 1 of 84 with beat the drafts, 1 of 84 at effort `xhigh`, none in the other two arms.

What limits this part:

- **The equal-token arm was chosen after the batch was scored,** and it used 29% more tokens than the prompt, not the same number.
- **The count of original replies is at its ceiling at effort `high`.** 28 of 28 cannot show how far ahead more thinking is. The gap closed is the measure with room left.
- **One model, 4 replies a cell, calls made in one day.**
- **The set-up differs from the Claude one.** Codex keeps its own system instructions, and its effort levels are not the same scale as Claude's. Figures should not be compared across the two vendors.
- **Nothing was learned about gpt-6.3-astra** beyond its plain replies leaving room on 3 of 12 tasks.

The records were scored once by the runner and again, independently, by [`lab/gpt_rescore.py`](lab/gpt_rescore.py). The two agree.

## 4. What the results support

| You want | Do this | What it rests on |
|---|---|---|
| A different answer to an open request | Add one line: "Give unusual answers that most people would not think of." | Items shared with plain replies fell from 69% and 78% to 10% and 18%. Whether the answers are better was not measured |
| Answers that differ from run to run | List the answers already given and ask for ones that differ from them too | Repeats between replies fell to 0% |
| A better answer on a scored task | Raise the thinking effort first | Sonnet: 23 of 28 original replies against 7 of 56, for the same tokens as the prompts. gpt-6.2-astra: 28 of 28 against 5 of 56, at about 1.3 times the prompt's tokens |
| A better answer, and effort cannot be raised or costs too much | Show three plain answers and ask for one that beats all of them | Planned tests in two studies and in the OpenAI replication, all confirmed against a plain request |
| To avoid wrong answers | Ask to beat shown answers, never only to differ from them | "Differ from these" gave 18 wrong answers of 40 where one answer is right |
| Not worth trying on a scored task | "Think outside the box", brainstorm and select, analogies, the one line | 0 to 2 original answers in 6 to 12 tries each |

## 5. Limits

- **Quality on open requests was not measured.** On open requests the only measure is words shared with plain replies. "Better" is claimed only where a program scores the answer.
- **"Original" is relative.** It means beating or leaving the model's own plain answers, not being new to the world. No reply went above a best known value.
- **Tasks.** Bounds, conditions, small constructions, eleven short-answer puzzles and five open requests answered as short lists. Essays, designs, strategies, code and long work were not tested.
- **Small samples.** Usually 5 or 6 answers per mechanism, model and task in the first two studies, and 4 in the third. About sixty arms were tried in the exploratory part, so a single exploratory result near p = 0.03 is weak. The planned tests are the confirming batch's four, the third study's one and its replication's one.
- **The third study's planned test passed by the smallest margin its design allows** (7 tasks, p = 0.031), and its Sonnet task set was fixed after the pilot's plain replies were seen, by a rule written before them.
- **The Opus part of the third study is not a test.** Three tasks, one dropped on cost, and the comparison against thinking longer rests on a reading made after the fact.
- **Tokens were matched on average, not task by task.**
- **Three models from two vendors, in one month.** The first two studies and the skill tests ran on Claude only. The OpenAI replication covers the third study on one model, and its plain arm at about equal tokens was chosen after its batch was scored (section 3.9).
- **The skill tests had no shell,** 3 to 8 calls a cell, and bars set by the author of the changes being tested.
- **A reference value was corrected after scoring.** One best known value in the third study was entered wrongly and fixed once an Opus reply exceeded it. Only the gap-closed measure on that task used it. All 912 checked values were then compared with their references.

## 6. Related work

None of the mechanisms is a new idea. What this work adds is a controlled measurement on current models, with correctness checked by program, the split by aim, and the comparison against thinking longer.

- **Beat the drafts** is close to optimisation by prompting (Yang et al., OPRO, arXiv 2309.03409) and to program search with a model in the loop (Romera-Paredes et al., FunSearch, Nature 2023; AlphaEvolve).
- **Keep going** is close to Self-Refine (Madaan et al., arXiv 2303.17651). **The checker's report** is close to Reflexion (Shinn et al., arXiv 2303.11366) and to self-debugging.
- **Candidates and a critic** is a generate-then-select scheme, and brainstorm-then-select prompts are standard advice.
- **Shown examples** make people copy them (design fixation: Jansson and Smith 1991; Smith, Ward and Schumacher 1993).
- **Telling people to "be creative"** raises their originality scores (Harrington 1975), and scoring originality by rarity rewards the odd along with the good (Silvia et al. 2008). Both bear on the open-request result.
- **The originality test** is Graffiti's (Fajtlowicz; see TxGraffiti, arXiv 2409.19379). Fully listed answer spaces as a creativity bench were published as HypoSpace (arXiv 2510.15614).
- **Prompts for diverse ideas** are reported to help on open ideation (Meincke, Mollick and Terwiesch 2024).

## 7. What is in this repository

| Path | What it is |
|---|---|
| `README.md` | This report |
| `article/` | The same findings as an article, with every table as an image |
| `figures/` | The figures, and the scripts that draw them |
| `docs/research.md` | The full record: each study's setup, what it learned, what it changed, every result and its qualifications |
| `docs/mechanisms.md`, `docs/all-mechanisms.md` | Each mechanism's exact text, results, costs and limits, and the full list of what was tried |
| `docs/*-plan.md` | The plans written before the confirming batch, the third study, the skill tests and the OpenAI replication |
| `docs/decision-log.md`, `docs/reviews.md` | Working records: the lab notebook of the second and third studies, and six rounds of simulated reviews |
| `lab/` | The bench: tasks and checkers, prompt builders, the runner, scorers |
| `results/` | One JSON line per model call, with session identifiers removed, and the scorers' printed output |
| `first-study/` | The first study's record, puzzles, checkers and puzzle answers |
| `skill/` | The skill text as last tested, its earlier frozen versions and its test runs. Kept for the record, not as a release |

## 8. Reproducing the figures

No command below calls a model. They read the records in `results/`.

```sh
python3 -B lab/test_lab.py                                  # checks the bench
python3 -B lab/robust.py                                    # bound tasks, every arm, with rounding removed
python3 -B lab/opencells.py                                 # open requests: overlap and sign tests
python3 -B lab/confirm.py score                             # the confirming batch and its four tests
python3 -B lab/study3report.py score --model sonnet         # third study, Sonnet, with the planned test
python3 -B lab/study3report.py score --model opus --drop snake
python3 -B lab/study3follow.py score                        # the follow-up at effort high
python3 -B lab/study3extra.py all                           # the readings made after the fact
python3 -B lab/gpt_rescore.py                               # the OpenAI replication, scored again from its records
python3 -B lab/skilluse.py fz4summary                       # the last retest of the installed skill
```

The comments in `lab/` name documents such as `research.md` and `study3-plan.md`. They are in `docs/`. Running a batch again calls `claude -p` on a Claude subscription and is capped by `--max-cost`. The replication's runner, `lab/gpt_study3.py`, calls the Codex command line on a ChatGPT subscription. The charts are drawn by the scripts in [`figures/`](figures/).

## 9. Costs

Costs are the API prices the command line reports for each call. The calls ran on a subscription.

| Part | Calls | Recorded cost |
|---|---|---|
| Confirming batch | 416 | $27.99 |
| Third study: pilot, pricing and batch | 315 | $171.81 |
| Third study: two follow-ups | 32 | $46.10 |
| The installed skill, four runs | 466 | $179.94 |
| OpenAI replication: two pilots, batch and follow-up | 240 | No price recorded (1.31 million output tokens on a ChatGPT subscription) |

The exploratory batches and cross-tests of the second study (about 2,400 calls) were cheap per call and their costs are in `docs/decision-log.md`.

## How the work was done

The benches, runners and analyses were written and run with Claude Code. The OpenAI replication was run with OpenAI's Codex, which stopped at each checkpoint of its plan for review, and its records were scored again with Claude Code. The author set the questions, approved each batch and its budget before it ran, and made the decisions recorded in the log. The review rounds in `docs/reviews.md` are by Claude subagents in role, not by people. Their requests are the reason several of the controls exist.

## Licence

MIT. See [`LICENSE`](LICENSE). The prompt texts may be used in any prompt.
