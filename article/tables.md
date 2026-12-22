# Tables for the article

Each section below is one table. `figures/make_tables.py` turns each into `article/images/<id>.png`.
The section heading is the file name, `title:` is printed above the table and `note:` below it.

## table-01-tasks
title: What the models were asked for, and what a program checked
note: No answer in any study was judged by a person or by a model.

| Study | Task | What a program checks |
|---|---|---|
| 1 | Eleven short-answer puzzles: a word with given letters, a number with given properties, points on a grid, and four classics altered so the famous answer is wrong | Whether the answer is right, and whether it is on a list of known answers |
| 2 | An upper bound on the number of divisors of every integer from 2 to 20,000 | Right on every integer, and tighter than every plain answer on at least one |
| 2 | An upper bound on the number of best moves in 627 tic-tac-toe positions | Right on every position, and tighter than every plain answer on at least one |
| 2 | Five open requests answered as short lists: cafe names, uses for a brick, gifts, essay titles, party themes | The share of items that also appear in plain replies. Quality is not measured |
| Confirming batch | Upper bounds on two new quantities, over 5,912 permutations and 27,474 graphs | The same test as the other bounds |
| 3 | Seven small constructions: queens on a board, addition chains, worst inputs for a sort, points in a square (two tasks), longest paths (two tasks) | Whether the construction is valid, and its score against the best known value |

## table-02-mechanisms
title: The prompts that were compared
note: The exact texts are in docs/mechanisms.md. About sixty variants were tried in all; these are the ones the results turn on.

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

## table-03-think-differently
title: Asking the model to think differently, on tasks with a score
note: Original answers on the two bound tasks of the second study. The last two rows are for comparison. Sonnet's keep going figure is with rounding removed.

| Added to the prompt | Opus | Sonnet |
|---|---|---|
| "Think outside the box" | 1 of 6 | 0 of 6 |
| Brainstorm twelve answers, then select | 2 of 6 | 0 of 6 |
| Name a principle or an idea from another field first | 0 of 6 | 0 of 6 |
| List answers with how likely others are to give each | 0 of 6 | 0 of 6 |
| Candidates and a critic | 0 of 12 | 0 of 12 |
| One line asking for unusual answers | 1 of 12 | 0 of 12 |
| Nothing (plain request) | 1 of 48 | 0 of 48 |
| Keep going, with one licensed long shot | 20 of 24 | 4 of 24 |
| Beat the drafts | 18 of 18 | 15 of 18 |

## table-04-different-vs-better
title: A different answer and a better answer need different prompts
note: Each cell is Sonnet / Opus. Open requests: lower means further from what plain replies share. Scored tasks: answers right on every case that beat every plain answer somewhere.

| Prompt | Open requests: items also in plain replies | Puzzles: answers beyond the known list | Scored tasks: original answers |
|---|---|---|---|
| Plain request | 69% / 78% | 0 of 40 / 0 of 39 | 0 of 48 / 1 of 48 |
| One line | 10% / 18% | 17 of 20 / 18 of 20 | 0 of 12 / 1 of 12 |
| Candidates and a critic | 18% / 14% | 20 of 20 / 19 of 20 | 0 of 12 / 0 of 12 |
| Keep going | 51% / 63% | 2 of 20 / 4 of 20 | 4 of 24 / 20 of 24 |
| Beat the drafts | 6% / 14% | 14 of 20 / 13 of 20 | 15 of 18 / 18 of 18 |

## table-05-confirming-tests
title: The confirming batch: four tests written down before the first call
note: Two new tasks, 416 calls. Fisher's exact test, two-sided, the two tasks pooled, corrected together by Holm's method. Three of the four rest on one of the two tasks.

| Claim | Original replies | Difference (95% interval) | Corrected p |
|---|---|---|---|
| Beat the drafts beats a plain request, Opus | 22 of 40 against 1 of 48 | 53 points (35 to 67) | 0.00000003 |
| Beat the drafts beats a plain request, Sonnet | 17 of 40 against 0 of 48 | 42 points (27 to 58) | 0.0000004 |
| Keep going beats a plain request, Opus | 13 of 40 against 1 of 48 | 30 points (15 to 46) | 0.0003 |
| Keep going beats a plain request at high effort, Opus | 13 of 40 against 1 of 40 | 30 points (14 to 46) | 0.0007 |

## table-06-third-study-sonnet
title: Third study, Sonnet: original replies on seven new kinds of task
note: 140 calls. Plain and the two mechanisms ran at default effort. Tokens and cost count the three draft calls. Level 4 is beat the drafts followed by keep going.

| Task | Plain | Plain, effort high | Beat the drafts | Level 4 |
|---|---|---|---|---|
| Queens on a board | 1 of 8 | 2 of 4 | 4 of 4 | 4 of 4 |
| Addition chains | 0 of 8 | 4 of 4 | 4 of 4 | 2 of 4 |
| Worst inputs for a sort | 0 of 8 | 4 of 4 | 0 of 4 | 2 of 4 |
| Points spread in a square | 1 of 8 | 4 of 4 | 3 of 4 | 2 of 4 |
| Points with no small triangle | 2 of 8 | 4 of 4 | 2 of 4 | 3 of 4 |
| Longest path in a cube | 2 of 8 | 2 of 4 | 4 of 4 | 3 of 4 |
| Longest divisor chain | 1 of 8 | 3 of 4 | 2 of 4 | 4 of 4 |
| **All seven tasks** | **7 of 56** | **23 of 28** | **19 of 28** | **20 of 28** |
| Share of the gap to the best known value closed | 0.03 | 0.50 | 0.36 | 0.35 |
| Output tokens a reply | 6,900 | 59,900 | 57,800 | 48,000 |
| Cost a reply | $0.07 | $0.60 | $0.60 | $0.50 |

## table-07-third-study-opus
title: Third study, Opus: original replies on three of the tasks
note: 72 calls. Descriptive only: three tasks are too few for a test. A refused call counts as not original.

| Task | Plain | Plain, effort high | Keep going | Beat the drafts | Level 4 |
|---|---|---|---|---|---|
| Points spread in a square | 0 of 8 | 1 of 4 | 1 of 4 | 3 of 4 | 3 of 4 |
| Points with no small triangle | 1 of 8 | 2 of 4 | 2 of 4 | 3 of 4 | 2 of 4 |
| Longest divisor chain | 1 of 8 | 2 of 4 | 1 of 4 | 3 of 4 | 3 of 4 |
| **All three tasks** | **2 of 24** | **5 of 12** | **4 of 12** | **9 of 12** | **8 of 12** |
| Calls refused by the safety check | 0 of 24 | 0 of 12 | 4 of 12 | 1 of 12 | 3 of 12 |
| Output tokens a reply | 13,400 | 68,600 | 52,100 | 152,800 | 124,900 |
| Cost a reply | $0.27 | $1.38 | $1.05 | $3.11 | $2.55 |

## table-08-equal-tokens
title: At about the same number of tokens, more thinking does as well
note: Third study and its follow-ups. Tokens are output tokens a reply with draft calls counted. The Opus row for two plain replies was read from the records after the fact and is not a planned test.

| Model | What was run | Output tokens | Original replies |
|---|---|---|---|
| Sonnet | Plain request, default effort | 6,900 | 7 of 56 |
| Sonnet | **Plain request, effort high** | **59,900** | **23 of 28** |
| Sonnet | Beat the drafts | 57,800 | 19 of 28 |
| Sonnet | Level 4 | 48,000 | 20 of 28 |
| Sonnet | Beat the drafts at effort high | 161,000 | 23 of 28, with 5 calls refused |
| Opus | Plain request, default effort | 13,400 | 2 of 24 |
| Opus | Plain request, effort high | 68,600 | 5 of 12 |
| Opus | **The better of two plain replies at effort high** | **137,000** | **13 of 18 pairs** |
| Opus | Beat the drafts | 152,800 | 9 of 12 |
| Opus | Level 4 | 124,900 | 8 of 12 |

## table-09-skill-installed
title: The packaged skill, run as a person would run it
note: Two bound tasks, 8 calls a cell, original replies with rounding removed. One of six planned tests passed (level 4 on Opus). Level 2 is keep going, level 3 is beat the drafts, level 4 is both.

| What was run | Sonnet | Opus |
|---|---|---|
| No skill | 0 of 8 | 0 of 8 |
| Skill, level 2 named | 1 of 8 | 3 of 8 |
| Skill, level 3 named | 2 of 8 | 5 of 8 |
| Skill, level 4 named | 1 of 8 | 6 of 8 |
| **No skill, thinking effort raised to the maximum** | **6 of 8** | **7 of 8** |

## table-10-what-to-do
title: What the results support
note: "Scored task" means a task where a program or a number says which answer is better.

| You want | Do this | What it rests on |
|---|---|---|
| A different answer to an open request | Add one line: "Give unusual answers that most people would not think of." | Items shared with plain replies fell from 69% and 78% to 10% and 18%. Whether the answers are better was not measured |
| Answers that differ from run to run | List the answers already given and ask for ones that differ from them too | Repeats between replies fell to 0% |
| A better answer on a scored task | Raise the thinking effort first | Sonnet: 23 of 28 original replies against 7 of 56, for the same tokens as the prompts. gpt-6.2-astra: 28 of 28 against 5 of 56, at about 1.3 times the prompt's tokens |
| A better answer, and effort cannot be raised or costs too much | Show three plain answers and ask for one that beats all of them | Planned tests in two studies and in the OpenAI replication, all confirmed against a plain request |
| To avoid wrong answers | Ask to beat shown answers, never only to differ from them | "Differ from these" gave 18 wrong answers of 40 where one answer is right |
| Not worth trying on a scored task | "Think outside the box", brainstorm and select, analogies, the one line | 0 to 2 original answers in 6 to 12 tries each |

## table-11-openai
title: The third study repeated on an OpenAI model, gpt-6.2-astra
note: Seven tasks, 168 calls, none refused. Tokens are output tokens a reply with draft calls counted. Effort low is this model's default. The last two rows were run after the first three were scored.

| What was run | Output tokens | Original replies | Share of the gap to the best known value closed |
|---|---|---|---|
| Plain request, effort low | 1,300 | 5 of 56 | 0.02 |
| Plain request, effort medium | 3,500 | 10 of 28 | 0.22 |
| Beat the drafts, effort low | 9,200 | 26 of 28 | 0.51 |
| **Plain request, effort high** | **11,900** | **28 of 28** | **0.76** |
| Plain request, effort xhigh | 17,600 | 28 of 28 | 0.83 |
