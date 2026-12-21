# Creativity engine

A framework for getting original ideas out of language models, built by iteration: test a set of mechanisms, keep what works, use the survivors to propose new mechanisms, and repeat. This file is the living record. Status as of 2026-11-27: round 0 complete; round 1 scored on two local models; rounds 2 and 3 complete on one local model; human ratings not yet done, so every value number rests on an unchecked judge; the frontier check and the held-out tasks not started.

## The grid

A mechanism is defined by the failure it counters and the point where it intervenes. Empty cells are where new mechanisms are most likely to be found.

| Failure | Input | Generation | Selection | Iteration |
|---|---|---|---|---|
| **Pull to the mode**: the default answer is the most likely one | `distant_transfer`, `need_first_transfer` | `exhaust_obvious`, `remove_keystone` | empty | `staged_constraints` |
| **Anchoring**: ideas made in one context converge | empty | `parallel_cross` | empty | empty |
| **Staying in the frame**: the question's assumptions go unchallenged | `assumption_inversion` | empty | empty | `flaw_inversion` |
| **Consensus taste**: the model prefers what is already valued | empty | empty | `generator_critic` | empty |
| **No stake**: nothing bothers the model for long | human: private input | empty | empty | empty |
| **No contact with reality**: ideas are never tested | empty | empty | empty | `stress_rewrite` (simulated); human: reality loop |
| **Breaking the brief**: unusual answers stop fitting the request (found in round 1) | empty | empty | empty | the repair step: `constraint_repair`, `flaw_inversion_repair`, `assumption_inversion_repair`, `generator_critic_repair` |

`transfer_critic_repair` (round 3) is a composition across three cells: forced distant inputs, a critic at selection, and the repair step at iteration.

Round 4 added candidates in three more cells: `critic_ban` and `critic_ban_checked` (pull to the mode, at input and selection: the answers already given are shown and excluded), `critic_checked` (breaking the brief, at selection instead of iteration) and `parallel_critic` (anchoring, at generation and selection).

## Mechanisms

Code is in [engine/mechanisms/](engine/mechanisms/): `seed.py` (round 1), `round2.py`, `round3.py` and `round4.py`. Status is one of untested, supported, dropped. Statuses down to `remove_keystone` are from rounds 1 to 3 on local models, with the judge not yet checked against human ratings, so all of them are provisional. The last seven rows are the round 4 candidates, with statuses from puzzle runs on Claude models; they are run by name and are not part of `--mechanisms all`.

| Mechanism | What it does | Calls | Status |
|---|---|---|---|
| `baseline` | One plain call | 1 | reference |
| `best_of_3` | Three plain answers, the model picks the most original that fits | 4 | reference (matched budget); no novelty gain over one plain call |
| `exhaust_obvious` | Lists the 10 expected answers, then bans them | 2 | weak: moves off the default, but mostly to other known ideas |
| `distant_transfer` | Borrows a mechanism from a randomly assigned unrelated field | 2 | mixed: largest novelty gain, value falls; needs a repair step |
| `assumption_inversion` | Lists shared assumptions, answers with a random one made false | 2 | mixed: large novelty gain, value falls; needs a repair step |
| `parallel_cross` | Three answers from separate contexts, then a cross of two | 4 | borderline: modest gain on both distances at double the calls |
| `generator_critic` | Eight candidates without judgment, then a critic picks the least expected workable one | 2 | supported on the larger model (provisional); best on both models, but loses some value on the small one |
| `staged_constraints` | Wild answers first, then the wildest is made workable | 2 | dropped in this form: a third of answers fail the gate |
| `constraint_repair` | `distant_transfer`, then a check against the brief's constraints and a rewrite | 4 | supported as an add-on step: recovers about half of its parent's value loss and keeps the distance |
| `flaw_inversion` | Plain answer, its worst flaw, then a redesign with the flaw as the feature | 3 | promising alone, value drops on constrained tasks; better with the repair step |
| `flaw_inversion_repair` | `flaw_inversion`, then the repair step | 5 | supported (provisional): the first new mechanism to pass the rule; level with `generator_critic` at 5 calls against 2 |
| `assumption_inversion_repair` | `assumption_inversion`, then the repair step | 4 | mixed: repair recovers about half the value loss, still below `best_of_3` on value |
| `generator_critic_repair` | `generator_critic`, then the repair step | 4 | control, not recommended: no value gain and a little distance lost when the parent already fits the brief |
| `transfer_critic_repair` | Four candidates forced from four random fields, a critic's pick, then the repair step | 4 | mixed: 52% novel and good, value drop remains; strongest of the top arms on stories |
| `need_first_transfer` | The underlying need, how three unrelated settings met it, the shared principle, then an answer | 3 | mixed: mid-table on both |
| `stress_rewrite` | Plain answer, where it would fail, then a new answer built around that | 3 | mixed: small distance gain, small value drop |
| `remove_keystone` | Plain answer, the element it depends on most, then an answer without it | 3 | weak: smallest distance gain of the five |
| `critic_unnumbered` | `generator_critic` with the candidates shown without numbers and the critic asked for the answer itself | 2 | supported on puzzles on all three Claude models: as many non-default answers as `generator_critic`, far fewer wrong ones; within 4 points of the 4-call repair version on Sonnet and Opus. Replaces `generator_critic` as the default 2-call mechanism |
| `critic_checked` | `critic_unnumbered`, with the critic told to check every candidate against the request before choosing | 2 | no gain over `critic_unnumbered` |
| `critic_ban` | `critic_unnumbered`, shown the answers its earlier samples gave and told to avoid them | 2 | dropped: more variety, but many wrong answers, and it avoids the right answer where only one exists |
| `critic_ban_checked` | `critic_ban` with the check, and told to repeat a correct answer when every correct one is taken | 2 | supported on puzzles on all three Claude models for variety: about half again as many different answers at the same validity; the plain default returns among them. On Haiku it loses validity where only one answer is right; on Sonnet and Opus it does not |
| `parallel_critic` | Three candidate lists from separate contexts, pooled for one critic | 4 | dropped: no gain at double the calls |
| `critic_one_prompt` | `critic_unnumbered` with both steps as instructions in one prompt; the answer follows a marker line | 1 | supported on puzzles on Sonnet and Opus for leaving the default with no wrong answers (165 of 165 valid). Weaker than the two-call version at getting past the known answers: on Opus 55% of its answers are beyond the known list against 95%. Not run on Haiku |
| `critic_one_prompt2` | `critic_one_prompt` reworded: worked candidates, the critic discards failing and famous candidates, and the answers already given are shown and excluded | 1 | supported on puzzles on Sonnet and Opus: matches the two-call `critic_ban_checked` on variety and on answers beyond the known ones, in one call. Loses a few word-puzzle answers to rare words the word list rejects. The best form so far for the final prompt |

Two human-in-the-loop mechanisms are not automated and will be tested by hand: **private input** (the person supplies knowledge the model cannot have) and **reality loop** (the idea is tested and the result fed back).

Random choices inside a mechanism (the field, the assumption) are made by a seeded generator, not by the model, because a model asked to pick "something unrelated" picks the same few things.

## How originality is scored

Training data cannot be inspected, so distance from it is estimated with several signals, reported side by side.

| Signal | Definition | Status |
|---|---|---|
| Default distance | Mean cosine distance to the 3 nearest of the same model's plain answers to the task (30 per task) | built, tested |
| Consensus distance | Same, against every tested model's plain answers | built |
| Known distance | The answer is reduced to a one-line gist, then compared with the nearest entry in a pool of about 255 known ideas per task (listed by two local models, plus the expected-answer lists from `exhaust_obvious`) | built; group comparisons only (see tests) |
| Set diversity | Mean pairwise distance among a mechanism's answers to one task | built |
| Value | Judge model rates fit, coherence and worth from 1 to 5; value is their mean; the gate requires fit and coherence of at least 3 | built, tested |
| Surprisal | Mean per-token negative log-probability of the answer, given the task, under `Llama-3.2-3B-Instruct-4bit` (a different family from the generators) | built; group comparisons only (see tests) |

A mechanism counts as working when novelty rises and value does not fall against `best_of_3`. Novelty and value are not blended into one number.

The three novelty signals answer different questions. Default distance: is this what the model says by default? Known distance: is anything like it in a wider list of known ideas? Surprisal: is the text unexpected to an independent model? Default distance is the most stable and the least demanding; known distance is the closest to originality and is the one used for "novel and good".

## The puzzle track (added 2026-12-02)

Open tasks have a measurement problem that showed up in the first blind ratings: a person cannot tell whether a story premise is new or a copy of something they have not read, and the pool of known ideas has the same gap. The puzzle track avoids it by using tasks where a program decides whether an answer is right, and where the known approaches can be listed.

Each puzzle in [puzzles.yaml](puzzles.yaml) has a checker and a list of known approaches or answers:

| Type | Puzzles | What the checker does | Known list |
|---|---|---|---|
| Banned-tool code | `p1` to `p6`: a small function with the obvious operators banned (parity without `%`, addition without `+`, larger of two without comparisons, reversing without slicing, product without `*`, absolute value without `abs`) | Parses the code, rejects banned constructs, runs it on test cases in a separate limited process | Five to seven approach families per puzzle |
| Arithmetic | `p7`: digits 1 to 9 in order making 100; `p8`, `p9`: two hard "make 24" puzzles with one solution each | Checks the numbers used and evaluates with exact fractions | Published solutions |
| Retrieval | `p10`: all five vowels once in alphabetical order; `p11`: nine letters or more from the top keyboard row; `p19`: a number equal to the sum of the cubes of its digits; `p20`: a square whose reversal is a different square | Checks the property; words are looked up in the system word list | The usual answers |
| Altered classic | `p12` to `p15`: river crossing, water jugs, snail in a well and the three doors, each with one detail changed so the famous answer is wrong | Compares with the one right number | Not applicable: one answer |
| Placement | `p16`: eight queens; `p17`: a 4 by 4 magic square; `p18`: 7 lattice points with at least 6 lines through 3 of them | Checks the arrangement; boards and squares are compared up to rotation and reflection | Famous squares; none for queens and points |
| Constrained writing | `p21`: a 15-word sentence without the letter e; `p22`: each word one letter longer than the last; `p23`: each word starts with the last letter of the one before | Checks the letters and word lengths | None: almost every sentence is different |
| Linking word | `p24` to `p26`: one word that joins to each of three given words | Looks each compound up in the word list | Not applicable |
| Optimisation | `p27`: a 6-mark ruler with all differences different; `p28`: 7 points in the unit square as far apart as possible; `p29`: the shortest code listing the primes below 100 | Checks validity and computes the score | The best known score |

Four numbers are reported per mechanism ([engine/puzzles.py](engine/puzzles.py)):

- **Valid**: correct and within the rules. Decided by code.
- **Valid and non-default**: valid, and not the most common plain answer or approach for that puzzle. For scored puzzles: better than the middle plain score.
- **Valid and beyond known**: valid, non-default, and not on the puzzle's known list. For scored puzzles: reaches the best known score. The usual plain answer never counts, whatever the list says.
- **Different valid answers per ten**: how many different valid answers the first ten tries give, averaged over puzzles. A mechanism that moves every answer to the same new one scores 1. Left out for code, scored puzzles and sentences.

Limits, stated up front:

- **This measures leaving the default while staying correct, not open-ended originality.** A listed approach that the model rarely uses still counts as known.
- **Sorting a valid code answer into an approach is done by a model.** Validity is not. With `--no-classify` the code answers are left unsorted and only their validity means anything.
- **The known lists were written by Claude** and are extended when a familiar answer turns up unlisted. "Beyond known" is only as good as the lists: `caesious`, `arsenious`, 407 and 371 are unlisted here and well known to puzzle enthusiasts.
- **The word list is old** (no plurals, no recent words), so a real word can be marked as not a word. Common endings are tried.
- **Puzzles with one answer only measure correctness.** The two "make 24" puzzles and the altered classics show whether a mechanism breaks right answers, which is what they are kept for.
- **A reply can contain a first attempt and a correction.** The checker reads the last code block that defines `f`. Reading the first one understated plain Sonnet on code by 30 points.
- **Three puzzles need changing.** `p27` is too easy for Claude models (every plain answer is optimal). Constrained writing has no measurable default, since sentences almost never repeat. On `p29` plain Sonnet already finds the best score known.

## Metric tests (round 0)

`uv run python -m engine.calibrate` checks the metrics against a known-answer set in [data/calibration/calibration.yaml](data/calibration/calibration.yaml): 3 tasks, each with 3 cliché answers, 3 unusual answers, 2 paraphrases, 1 word salad and 1 piece of grammatical nonsense. Result on 2026-11-24, with `qwen3.6:35b-a3b` as generator and judge:

| Check | Result | Verdict |
|---|---|---|
| Unusual answers outscore clichés on novelty | 89% of same-task pairs (threshold 80%) | pass |
| Junk fails the value gate, real answers pass it | 0 of 6 junk passed; 17 of 18 real answers passed | pass |
| Rewording barely moves novelty | largest shift 0.047 against a cliché-to-unusual gap of 0.137 | pass |
| Unrelated word lists outscore related ones | 41.8 against 16.6 | pass |
| Surprisal: unusual answers outscore clichés | 100% of same-task pairs (4.03 against 2.48 nats per token) | pass |
| Surprisal: rewording barely moves the score | largest shift 1.52, mean 0.57, against a gap of 1.55 | **fail** |

| Known distance: unusual answers outscore clichés | 96% of same-task pairs (0.295 against 0.188) | pass |
| Known distance: rewording barely moves the score | largest shift 0.097, mean 0.044, against a gap of 0.107 | **fail** |

The surprisal checks run with `uv run python -m engine.calibrate --surprisal`.

What the tests showed beyond pass or fail:

- **Surprisal is sensitive to wording.** Rewording one idea moved its score by up to the full cliché-to-unusual gap. It is used to compare groups of answers, where wording style averages out, and not to rank single answers. A mechanism that changes writing style could move surprisal without changing ideas, so it is read alongside default distance, which passed the rewording test.
- **Known distance needed two attempts.** Comparing full answers with one-line pool entries failed: plain answers scored as far from the pool (0.383) as unusual ones (0.378), because paragraph and one-liner embeddings differ in form. Reducing each answer to a one-line gist first fixed that (plain answers 0.15 to 0.23, unusual 0.21 to 0.37 across the three test tasks). The gist step adds wording noise, so like surprisal it fails the rewording test and is for group comparisons.
- **The pool has gaps.** An idea too mundane to be listed as a proposal is missing from it and scores as novel: a booking queue for library study rooms sits at 0.354, the level of the unusual test answers. The pool is only as wide as the two local models that wrote it; a frontier model or a web search would widen it.
- **Restating answers in one plain sentence before scoring was tried and rejected.** It did not reduce the wording sensitivity (largest shift 1.92) and it hid junk, because the restating model described word salad in fluent prose.
- **Novelty alone rewards junk.** Word salad scored a mean novelty of 0.558, above the unusual answers at 0.468. The value gate is what removes it.
- **The judge leans toward the familiar.** It rated clichés 4.67 and unusual answers 4.22 on value. A small drop in judged value for a more novel mechanism may be this lean, which is why the judge is checked against human ratings.
- **The known-answer set was written by Claude.** Its "unusual" items reflect one model's judgment and should be replaced with human-picked ones over time.

Deviation from the plan: the word task (Divergent Association Task) is scored with the local embedding model, so its scores are not comparable with the published human norms, which use GloVe vectors (a 2 GB download). It is used as an internal check only.

## The loop

1. Run the mechanisms and both baselines on the tuning tasks.
2. Score, report, and blind-rate about 30 answers to check the judge.
3. Mark each mechanism supported or dropped in the table above.
4. Give the results table and the grid's empty cells to the supported mechanisms, with the task "propose a new mechanism". The person picks candidates; they are implemented and go into step 1.
5. Review where the judge and the person disagreed, and where novelty rewarded junk; adjust the metrics and rerun the metric tests.
6. After two or three rounds, confirm the best mechanisms on a frontier model and on the held-out tasks.

**Where the loop ends (set by the person, 2026-12-03).** Once the results are good enough, the most promising mechanism is written into a prompt for a fresh Claude Code session, which is given this same project and asked to look for an unconventional way to do it. The mechanism is then tested on the work it came from. Before that prompt is drafted, the mechanism has to be tested in the form the prompt will use: as instructions inside one context. Every test so far ran its steps as separate calls.

## Commands

```bash
uv run python -m engine.calibrate
```

```bash
uv run python -m engine.run --out data/runs/round1.jsonl --models ollama:qwen3.6:35b-a3b --mechanisms all --tasks tuning --samples 10
```

```bash
uv run python -m engine.known --models ollama:qwen3.6:35b-a3b,ollama:gpt-oss:20b --harvest data/runs/round1.jsonl
```

```bash
uv run python -m engine.score data/runs/round1.jsonl --surprisal
```

```bash
uv run python -m engine.report data/runs/round1.scored.jsonl
```

```bash
uv run python -m engine.paired data/runs/round3.scored.jsonl flaw_inversion_repair:flaw_inversion constraint_repair:distant_transfer
```

```bash
uv run python -m engine.rate data/runs/round1.jsonl --n 30
```

```bash
uv run python -m engine.run --out data/runs/puzzles_sonnet.jsonl --models claude:claude-sonnet-5-5 --mechanisms all --tasks puzzles --samples 10 --baseline-samples 30
```

```bash
uv run python -m engine.puzzles data/runs/puzzles_sonnet.jsonl data/runs/puzzles_sonnet.w2.jsonl data/runs/puzzles_sonnet.w3.jsonl --no-classify
```

`engine.paired` compares a mechanism with the exact answer it started from (child:parent), for arms that reuse another arm's answer.

`engine.puzzles` checks and reports a puzzle run. It takes several result files, so a run can be split across workers. On the Claude route there is no seed, so two workers must never produce the same answer at the same time: keep each parent mechanism and the mechanisms that reuse its answers in one worker.

Local runs take `--yield-to-others`: the Ollama server is shared with another project, and loading the 23 GB generator next to that project's model exhausts GPU memory, after which every reply comes back empty. With the flag the run stops (exit 3) when another model is loaded or after five empty replies in a row, and a wrapper waits and reruns.

Run surprisal scoring only after generation has finished: the scorer and the 23 GB generator together push a 32 GB machine into swap.

Runs are resumable: rerunning the same command skips finished rows. Tasks are in [tasks.yaml](tasks.yaml): 12 for tuning and 4 held out.

## Models

- Local, through Ollama: `qwen3.6:35b-a3b` (generation and judge), `qwen3:4b` (second generator), `qwen3-embedding:0.6b` (embeddings).
  From 2026-12-03 the local models are no longer used to generate answers under test (the person's decision: the mechanisms are for strong models, so only Claude results count). They remain in use for scoring: the judge, the one-sentence restatements and the embeddings.
- Local, through `mlx-lm`: `mlx-community/Llama-3.2-3B-Instruct-4bit` (surprisal scorer, 1.8 GB, in the Hugging Face cache).
- Frontier, through the Claude subscription: `claude:<model>` runs one fresh `claude -p` process per call. First run on 2026-12-02 with `claude-haiku-5-5` and `claude-sonnet-5-5`. There is no seed or temperature, thinking is on, and the tool adds about 900 to 1,900 tokens of its own context to each call. Each call's usage is logged to `data/cache/claude_usage.jsonl`. A model now and then declines a harmless puzzle; the call is retried once and then the answer is skipped. The mechanisms are meant for models of this strength, so these results outrank the local ones.
- Manual: `manual:<label>` writes prompts to `data/manual/out/` and reads replies from `data/manual/in/`.

## Findings by round

### Round 0 (2026-11-24)

Harness built, metric tests pass (above). A pipeline smoke test (one task, 5 samples per arm, `qwen3:4b`) ran end to end; it is too small to say anything about mechanisms. The same seed reproduces the same output on both local models.

### Round 1 (2026-11-24, `qwen3.6:35b-a3b`)

12 tuning tasks, 30 plain answers and 10 answers per mechanism per task, 1,200 answers, none skipped. Full table in [data/runs/round1.scored.report.md](data/runs/round1.scored.report.md). Differences are against `best_of_3`, mean over tasks, with 95% bootstrap intervals.

| Mechanism | Calls | Default distance | Known distance | Value (1 to 5) | Gate pass | Novel and good |
|---|---|---|---|---|---|---|
| `baseline` | 1 | 0.140 (absolute) | 0.162 (absolute) | 4.66 (absolute) | 99% | 10% |
| `best_of_3` | 4 | 0.134 (absolute) | 0.162 (absolute) | 4.68 (absolute) | 100% | 12% |
| `generator_critic` | 2 | +0.176 [+0.141, +0.211] | +0.058 [+0.025, +0.089] | -0.07 [-0.18, +0.03] | 98% | 50% |
| `parallel_cross` | 4 | +0.090 [+0.067, +0.113] | +0.050 [+0.028, +0.071] | -0.16 [-0.31, -0.04] | 95% | 47% |
| `assumption_inversion` | 2 | +0.210 [+0.168, +0.252] | +0.082 [+0.061, +0.104] | -0.61 [-0.96, -0.32] | 85% | 44% |
| `distant_transfer` | 2 | +0.218 [+0.181, +0.261] | +0.098 [+0.072, +0.125] | -0.84 [-1.15, -0.55] | 81% | 42% |
| `exhaust_obvious` | 2 | +0.136 [+0.111, +0.160] | +0.033 [+0.002, +0.063] | -0.15 [-0.36, -0.01] | 94% | 36% |
| `staged_constraints` | 2 | +0.215 [+0.171, +0.261] | +0.125 [+0.093, +0.156] | -1.26 [-1.76, -0.80] | 67% | 25% |

"Novel and good" is the share of answers beyond the 90th percentile of plain answers on known distance for their task that also pass the gate with value of at least 4. For scale, on the known-answer set clichés average 0.188 on known distance and unusual answers 0.295.

Findings:

- **Sampling more and picking does not help.** `best_of_3` matches one plain call on both distances. The model's plain answers sit in a narrow cluster, so choosing among them changes little.
- **Against a wider reference the gains shrink, and the ranking changes.** Measured from the model's own defaults, `exhaust_obvious` and `generator_critic` looked strongest (78% and 88% novel and good). Measured from the known-ideas pool they fall to 36% and 50%. Banning the ten expected answers mostly moves the model to other known ideas: `exhaust_obvious` answers average 0.195, about the cliché level.
- **`generator_critic` is still the only mechanism without a measurable value drop**, and has the highest novel-and-good share (50%). It gains nothing on story premises (+0.001 known distance).
- **The mechanisms that travel furthest lose the most value.** `distant_transfer`, `assumption_inversion` and `staged_constraints` have the largest known-distance gains and the largest value drops.
- **Value falls where the brief has constraints.** Value change by task type (ideation, story, hypothesis, constrained): `distant_transfer` -0.99, -0.24, -0.97, -1.17; `assumption_inversion` -0.91, -0.12, -0.32, -1.09; `staged_constraints` -1.43, -0.07, -1.34, -2.20. The loss is mostly on the fit scale (answers break or ignore the brief).
- **The three novelty signals agree only partly.** Across all answers, known and default distance correlate at 0.65, known distance and surprisal at 0.41.

What these numbers do not show:

- **The value numbers are unverified.** The judge rated clichés above unusual answers on the known-answer set, and it is lenient on story premises (a premise about brains being eaten by a giant strawberry scored 4.67). Human blind ratings have not been done.
- **Known distance is bounded by its pool.** See the gap described under the metric tests.

Ideas this suggests for round 2: a repair step that rechecks the brief's constraints after `distant_transfer` and `assumption_inversion`; a critic step added to the high-distance mechanisms, since the critic is what kept value up; mechanism variants per task type; and a frontier model as enumerator for the known-ideas pool.

### Round 1, second model (2026-11-25, `qwen3:4b`)

Same design; 1,199 of 1,200 answers (one `staged_constraints` answer came back empty twice and is left out). Full table in [data/runs/round1_qwen4b.scored.report.md](data/runs/round1_qwen4b.scored.report.md). The judge, gist writer, known-ideas pool and scorer are the same as for the larger model. This model writes shorter answers (median 38 words against 65 to 70), so mechanisms are compared within each model only.

| Mechanism | Default distance | Known distance | Value (1 to 5) | Gate pass | Novel and good |
|---|---|---|---|---|---|
| `baseline` | 0.167 (absolute) | 0.195 (absolute) | 4.53 (absolute) | 96% | 10% |
| `best_of_3` | 0.165 (absolute) | 0.192 (absolute) | 4.61 (absolute) | 99% | 8% |
| `generator_critic` | +0.143 [+0.113, +0.173] | +0.036 [+0.012, +0.063] | -0.36 [-0.59, -0.17] | 91% | 27% |
| `exhaust_obvious` | +0.126 [+0.094, +0.159] | +0.039 [+0.012, +0.069] | -0.41 [-0.70, -0.18] | 87% | 22% |
| `parallel_cross` | +0.042 [+0.026, +0.058] | +0.032 [+0.013, +0.049] | -0.30 [-0.53, -0.13] | 92% | 22% |
| `assumption_inversion` | +0.110 [+0.082, +0.136] | +0.054 [+0.032, +0.078] | -1.17 [-1.49, -0.84] | 62% | 19% |
| `distant_transfer` | +0.135 [+0.110, +0.161] | +0.065 [+0.043, +0.088] | -0.92 [-1.22, -0.61] | 79% | 18% |
| `staged_constraints` | +0.174 [+0.137, +0.211] | +0.097 [+0.062, +0.137] | -1.72 [-2.26, -1.18] | 43% | 18% |

What held on both models:

- `best_of_3` gives no novelty gain over one plain call.
- Every mechanism raises both distances, with intervals that exclude zero.
- `generator_critic` has the highest novel-and-good share; `staged_constraints` has the worst value and gate pass.
- The mechanisms with the largest distance gains have the largest value drops.

What did not hold:

- **On the small model every mechanism loses value, including `generator_critic` (-0.36).** Its "no value drop" result is specific to the larger model.
- **Novel-and-good shares are about half as high** (18% to 27% against 25% to 50%), though still above the plain answers' 8% to 10%.

Reading: a weaker model carries out a multi-step mechanism less well, so a mechanism's payoff depends on the model running it. This supports treating local results as a screen and rechecking survivors on a frontier model.

An operational note: `qwen3:4b` sometimes spent its whole token budget on reasoning and returned nothing, which first dropped 30 answers, 20 of them from `generator_critic`. The client now retries with a larger budget, which recovered 29.

### Round 2, candidate generation (2026-11-25)

Four meta tasks (`m1` to `m4` in [tasks.yaml](tasks.yaml)) gave the model the round 1 findings and asked for a new mechanism. Four mechanisms were run on them with `qwen3.6:35b-a3b`, 8 answers per task each, plus 15 plain answers per task: 188 candidates. Known distance used a pool of about 167 known creativity and prompting techniques per task. Table in [data/runs/round2_meta.scored.report.md](data/runs/round2_meta.scored.report.md).

| Mechanism | Known distance against plain | Value | Gate pass |
|---|---|---|---|
| plain answers | 0.234 (absolute) | 4.13 | 85% |
| `parallel_cross` | +0.006 [-0.029, +0.037] | 4.15 | 88% |
| `distant_transfer` | +0.071 [+0.037, +0.109] | 3.22 | 50% |
| `generator_critic` | +0.121 [+0.071, +0.176] | 2.94 | 25% |
| `assumption_inversion` | +0.142 [+0.103, +0.185] | 2.32 | 0% |

The mechanisms behaved differently here than on the round 1 tasks: `generator_critic` lost most of its value and `parallel_cross` gained no distance. This is 4 tasks and 8 answers per cell, so it is noted, not relied on.

The gate failures are mostly answers that left the task. With a long brief and several steps, the model often lost track of what was being asked: every `assumption_inversion` answer scored 1 on fit, proposing things like a privacy app or a puzzle box instead of a prompting procedure. Their high known distance is therefore not evidence of original mechanisms; they are far from a pool of techniques because they are not techniques. The gate removed them from the shortlist.

44 candidates passed the gate with value of at least 4, in 20 distinct clusters. Read by hand, most are variants of a few families. The shortlist below is Claude's distillation of those families into testable procedures; the source answers are given as task, mechanism and sample number.

| Candidate | Procedure | Source | Grid cell it would fill |
|---|---|---|---|
| `stress_rewrite` | Plain answer; list the three points where it would fail in practice; rewrite it around those failures | m4 distant_transfer #5, #4 | no contact with reality × iteration (a simulated test) |
| `flaw_inversion` | Plain answer; find its most serious flaw; redesign so that flaw is the central feature | m4 parallel_cross #3 | staying in the frame × iteration |
| `remove_keystone` | Plain answer; name the one element it depends on most; answer again with that element unavailable | m4 distant_transfer #2, m1 distant_transfer #2 | pull to the mode × generation |
| `need_first_transfer` | State the underlying need; find how three unrelated eras, cultures or fields met that same need; extract the shared principle; apply it to the brief and check each constraint | m2 generator_critic #1, m2 distant_transfer #0 | pull to the mode × input (source chosen by function, not at random) |
| `arbitrary_selector` | Five varied answers; build a selection rule from two of their hidden assumptions; pick by that rule instead of by "most original" | m3 parallel_cross #3 | pull to the mode × selection |

Two more candidates come from the round 1 analysis, not from the engine:

| Candidate | Procedure | Why |
|---|---|---|
| `constraint_repair` | After `distant_transfer`, list the brief's constraints, check the answer against each, and rewrite to satisfy them while keeping its unusual core | Value fell mostly where answers broke the brief |
| `transfer_then_critic` | Four `distant_transfer` answers from different fields, then a critic picks the least expected one that fits | The critic step is what kept value up on the larger model |

Caveat on the engine's candidates: none is new to the world. Stress testing is close to a pre-mortem, and flaw inversion is a known design heuristic. Whether they work here is an empirical question for the next run.

The person picked the recommended five: `stress_rewrite`, `flaw_inversion`, `remove_keystone`, `need_first_transfer` and `constraint_repair`. `arbitrary_selector` and `transfer_then_critic` were not tested.

### Round 2, test of the five candidates (2026-11-26, `qwen3.6:35b-a3b`)

Same design as round 1: 12 tuning tasks, 10 answers per mechanism per task, 600 new answers, none skipped. The round 1 answers were reproduced identically from the cache, so all thirteen arms share one table: [data/runs/round2.scored.report.md](data/runs/round2.scored.report.md). Differences are against `best_of_3`, with 95% bootstrap intervals.

| Mechanism | Calls | Known distance | Value (1 to 5) | Gate pass | Novel and good |
|---|---|---|---|---|---|
| `flaw_inversion` | 3 | +0.072 [+0.047, +0.101] | -0.28 [-0.53, -0.06] | 90% | 52% |
| `constraint_repair` | 4 | +0.083 [+0.059, +0.108] | -0.43 [-0.59, -0.29] | 93% | 52% |
| `generator_critic` (round 1) | 2 | +0.058 [+0.025, +0.089] | -0.07 [-0.18, +0.03] | 98% | 50% |
| `parallel_cross` (round 1) | 4 | +0.050 [+0.028, +0.071] | -0.16 [-0.31, -0.04] | 95% | 47% |
| `assumption_inversion` (round 1) | 2 | +0.082 [+0.061, +0.104] | -0.61 [-0.96, -0.32] | 85% | 44% |
| `distant_transfer` (round 1) | 2 | +0.098 [+0.072, +0.125] | -0.84 [-1.15, -0.55] | 81% | 42% |
| `need_first_transfer` | 3 | +0.081 [+0.056, +0.108] | -0.31 [-0.52, -0.13] | 93% | 42% |
| `stress_rewrite` | 3 | +0.048 [+0.025, +0.072] | -0.19 [-0.35, -0.07] | 97% | 41% |
| `exhaust_obvious` (round 1) | 2 | +0.033 [+0.002, +0.063] | -0.15 [-0.36, -0.01] | 94% | 36% |
| `remove_keystone` | 3 | +0.034 [+0.013, +0.055] | -0.09 [-0.18, -0.01] | 98% | 32% |
| `staged_constraints` (round 1) | 2 | +0.125 [+0.093, +0.156] | -1.26 [-1.76, -0.80] | 67% | 25% |

Paired change against the exact answer each mechanism started from:

| Mechanism | Started from | Known distance | Value | Gate pass |
|---|---|---|---|---|
| `constraint_repair` | `distant_transfer` answer | -0.015 [-0.027, -0.004] | +0.41 [+0.24, +0.59] | 81% to 93% |
| `flaw_inversion` | plain answer | +0.076 [+0.062, +0.091] | -0.27 [-0.41, -0.14] | 100% to 90% |
| `stress_rewrite` | plain answer | +0.052 [+0.040, +0.065] | -0.18 [-0.28, -0.09] | 100% to 97% |
| `remove_keystone` | plain answer | +0.038 [+0.025, +0.051] | -0.09 [-0.16, -0.03] | 100% to 98% |

Findings:

- **The repair step does what it was built for.** Applied to the same `distant_transfer` answers, it raised value by 0.41 and gate pass from 81% to 93% while giving up almost none of the distance. Its novel-and-good share is 52% against its parent's 42%. It is an add-on, so it can be attached to other high-distance mechanisms.
- **No candidate clearly beats the best of round 1.** `flaw_inversion` and `constraint_repair` reach 52% novel and good against `generator_critic`'s 50%; with 120 answers per arm that difference is within noise. `generator_critic` also does it in 2 calls with no measurable value drop.
- **By the rule set in advance, none of the five passes outright.** All five show a value drop against `best_of_3` whose interval excludes zero. `remove_keystone` (-0.09) and `stress_rewrite` (-0.19) drop least, but they also move least.
- **The trade-off from round 1 held:** more distance, less value. The repair step is the first thing that moved a mechanism off that line.
- **Value still falls most on constrained tasks**, including for `flaw_inversion` (-0.70 there against +0.07 on stories).

What the loop has and has not shown so far: one round of using the engine on itself produced a mechanism that ties the leader (`flaw_inversion`, from the engine's own proposals) and an add-on that measurably improves another mechanism (`constraint_repair`, from analysing round 1). It has not produced a step change, and every value number still rests on a judge that has not been checked against human ratings.

Ideas for round 3: attach the repair step to `flaw_inversion` and `assumption_inversion`; follow a high-distance generator with a critic and then a repair; drop `remove_keystone`, `exhaust_obvious` and `staged_constraints`.

### Round 3, the repair step on other mechanisms (2026-11-27, `qwen3.6:35b-a3b`)

Same design: 12 tuning tasks, 10 answers per mechanism per task, 480 new answers, none skipped. Earlier arms were reproduced from the cache, so all seventeen share one table: [data/runs/round3.scored.report.md](data/runs/round3.scored.report.md). Differences are against `best_of_3`, with 95% bootstrap intervals. Three arms from earlier rounds are repeated for comparison.

| Mechanism | Calls | Known distance | Value (1 to 5) | Gate pass | Novel and good |
|---|---|---|---|---|---|
| `flaw_inversion_repair` | 5 | +0.062 [+0.037, +0.088] | -0.06 [-0.17, +0.03] | 99% | 54% |
| `transfer_critic_repair` | 4 | +0.077 [+0.048, +0.104] | -0.36 [-0.58, -0.18] | 94% | 52% |
| `constraint_repair` (round 2) | 4 | +0.083 [+0.059, +0.108] | -0.43 [-0.59, -0.29] | 93% | 52% |
| `flaw_inversion` (round 2) | 3 | +0.072 [+0.047, +0.101] | -0.28 [-0.53, -0.06] | 90% | 52% |
| `generator_critic` (round 1) | 2 | +0.058 [+0.025, +0.089] | -0.07 [-0.18, +0.03] | 98% | 50% |
| `assumption_inversion_repair` | 4 | +0.068 [+0.047, +0.092] | -0.28 [-0.43, -0.15] | 93% | 49% |
| `generator_critic_repair` | 4 | +0.049 [+0.028, +0.069] | -0.09 [-0.20, +0.01] | 98% | 43% |

Paired change from the repair step, on the exact drafts it was given (`uv run python -m engine.paired`). These intervals resample tasks as well as answers, so they are wider than the ones in the round 2 table, which resampled answers only; the point estimates are the same.

| Repaired arm | Draft from | Known distance | Value | Gate pass | Novel and good | Fell below / rose above the novelty cut |
|---|---|---|---|---|---|---|
| `constraint_repair` | `distant_transfer` | -0.015 [-0.030, -0.000] | +0.41 [+0.16, +0.71] | 81% to 93% | 42% to 52% | 15% / 8% |
| `assumption_inversion_repair` | `assumption_inversion` | -0.014 [-0.029, +0.000] | +0.33 [+0.05, +0.66] | 85% to 93% | 44% to 49% | 19% / 8% |
| `flaw_inversion_repair` | `flaw_inversion` | -0.011 [-0.024, +0.004] | +0.21 [+0.03, +0.42] | 90% to 99% | 52% to 54% | 13% / 8% |
| `generator_critic_repair` (control) | `generator_critic` | -0.010 [-0.027, +0.008] | -0.02 [-0.11, +0.06] | 98% to 98% | 50% to 43% | 13% / 8% |

Findings:

- **The repair step generalises.** On three different parents it raised value and gate pass, and the size of the gain follows how much value the parent had lost (+0.41, +0.33, +0.21). On the control, whose drafts already fit the brief, it changed nothing in value, as predicted.
- **`flaw_inversion_repair` is the first new mechanism to pass the rule set in advance:** known distance rises (+0.062) and the value interval against `best_of_3` includes zero (-0.06 [-0.17, +0.03]). It is level with `generator_critic` on every number (54% against 50% novel and good is within noise at 120 answers per arm) and costs 5 calls against 2. So the loop has produced an equal to the round 1 leader, by a different route, not a better one.
- **Repair has a cost: it pulls some answers back toward the familiar.** In every arm more answers fell below the novelty cut than rose above it (13% to 19% against 8%), and default distance fell by 0.03 to 0.05. Where the parent had value to recover this is outweighed; on the control it is the whole effect, and the novel-and-good share fell from 50% to 43%. Rule of use: add the repair step only after a mechanism that breaks the brief.
- **The gain is on constrained and ideation tasks.** `distant_transfer` goes from 3.49 to 4.24 in value on constrained tasks and from 3.67 to 4.18 on ideation; `flaw_inversion` goes from 3.96 to 4.54 on constrained tasks. Stories do not move, since their drafts rarely broke the brief.
- **No mechanism leads on every task type.** Novel-and-good share by type:

| Mechanism | Ideation | Story | Hypothesis | Constrained |
|---|---|---|---|---|
| `generator_critic` | 80% | 3% | 67% | 50% |
| `flaw_inversion_repair` | 70% | 13% | 60% | 73% |
| `transfer_critic_repair` | 63% | 33% | 53% | 57% |
| `constraint_repair` | 70% | 43% | 40% | 57% |

  The critic-based mechanisms do almost nothing for stories, where the forced-distant-field family does best. One caution: plain story answers already sit far from the known pool (0.24 against about 0.13 to 0.15 for the other types), so the cut is high there and the story pool may simply be thin. Each cell is 30 answers. This is the first evidence for domain-specific variants.
- **The composition did not add up.** `transfer_critic_repair` (distant inputs, a critic, repair) scores 52%, the same as `constraint_repair` without the critic, and keeps a value drop of 0.36. Its drafts were not scored separately, so the repair's share of that result is unknown; the rewrite moved its drafts about as far as in the other arms (0.144 mean distance, 4 of 120 left word for word).
- **Three rounds have reached a plateau at about half.** The best five arms sit between 50% and 54% novel and good against 10% to 12% for plain answers. Further combinations of the same steps are unlikely to move this on this model; the open questions are now about the measurement (the judge, the pool) and about stronger models.

A correction made during this round: `flaw_inversion_repair` first ran on the wrong drafts. A reused arm that itself reused another arm lost its sample number, so every answer started from plain answer #0 for its task and only 12 of 120 drafts matched the parent's. `_reuse` now passes the sample number down; the arm was regenerated and all 120 drafts match. The discarded answers are in `data/runs/round3_flaw_repair_wrong_draft.jsonl`. The other repaired arms were checked the same way and matched 120 of 120.

What is still unverified: the judge has not been compared with human ratings; all of rounds 2 and 3 are on one local model; nothing has been run on the held-out tasks, which have no known-ideas pools yet.

Next: human blind ratings to check the judge; then `generator_critic`, `flaw_inversion_repair` and `constraint_repair` on a frontier model through the subscription (batch size to be agreed, starting with a 3-call usage check) and on the held-out tasks.

### Puzzle round 1 (2026-12-02 and 03, `claude-sonnet-5-5` and `claude-haiku-5-5`)

All sixteen mechanisms on all 29 puzzles: 30 plain answers and 10 answers per mechanism for each puzzle, 5,510 answers per model. Sonnet skipped none; Haiku declined 8. Code answers are not yet sorted into approaches, so for code only validity counts. Reports: [Sonnet](data/runs/puzzles_sonnet.puzzles.md), [Haiku](data/runs/puzzles_haiku.puzzles.md).

Each cell is valid / non-default / beyond known / different per ten.

| Mechanism | Calls | Sonnet | Haiku |
|---|---|---|---|
| plain answers | 1 | 97% / 12% / 9% / 1.5 | 91% / 10% / 7% / 1.8 |
| `generator_critic_repair` | 4 | 96% / 38% / 34% / 2.6 | 95% / 32% / 31% / 3.5 |
| `transfer_critic_repair` | 4 | 97% / 37% / 30% / 2.6 | 97% / 29% / 14% / 2.8 |
| `generator_critic` | 2 | 82% / 34% / 31% / 2.5 | 78% / 30% / 31% / 3.2 |
| `parallel_cross` | 4 | 89% / 36% / 18% / 2.0 | 81% / 37% / 18% / 2.8 |
| `staged_constraints` | 2 | 87% / 30% / 22% / 2.4 | 81% / 31% / 19% / 2.5 |
| `exhaust_obvious` | 2 | 74% / 28% / 19% / 2.6 | 70% / 27% / 28% / 2.9 |
| `stress_rewrite` | 3 | 88% / 36% / 11% / 2.1 | 84% / 33% / 10% / 2.3 |
| `flaw_inversion` | 3 | 93% / 30% / 14% / 2.3 | 89% / 19% / 8% / 2.3 |
| `flaw_inversion_repair` | 5 | 97% / 30% / 14% / 2.2 | 96% / 22% / 8% / 2.4 |
| `remove_keystone` | 3 | 83% / 25% / 4% / 1.6 | 70% / 22% / 3% / 1.9 |
| `assumption_inversion_repair` | 4 | 98% / 24% / 19% / 2.5 | 97% / 23% / 12% / 2.8 |
| `assumption_inversion` | 2 | 49% / 8% / 9% / 1.8 | 45% / 8% / 2% / 1.5 |
| `best_of_3` | 4 | 99% / 16% / 10% / 1.4 | 96% / 17% / 8% / 2.1 |
| `constraint_repair` | 4 | 98% / 16% / 12% / 1.5 | 98% / 15% / 9% / 2.1 |
| `distant_transfer` | 2 | 97% / 12% / 8% / 1.5 | 93% / 14% / 9% / 2.1 |
| `need_first_transfer` | 3 | 98% / 12% / 9% / 1.5 | 96% / 12% / 6% / 1.9 |

What the round showed:

- **Listing candidates in one reply and choosing away from the obvious one is what moves a strong model.** `generator_critic`, `transfer_critic_repair`, `parallel_cross`, `staged_constraints` and `exhaust_obvious` all make the model write several answers side by side. On Sonnet's retrieval puzzles `generator_critic` takes non-default answers from 14% to 92%, and on placement from 27% to 100%. Haiku shows the same (18% to 90%, 28% to 83%).
- **It is not the extra calls.** `best_of_3` spends four calls and returns the default: "typewriter" 10 times out of 10, "153" 10 out of 10, the same queens board 10 out of 10.
- **Analogy does nothing here.** `distant_transfer` and `need_first_transfer` match plain answers on both models. On open tasks with the local model these were among the better mechanisms.
- **Criticising the first answer and rewriting it lands on the second usual answer.** `stress_rewrite` reaches 36% non-default on Sonnet but 11% beyond known: "abstemious" becomes "facetious", 169 becomes 144.
- **Choosing the least expected answer breaks puzzles with one right answer.** `generator_critic` drops the altered classics from 100% to 32% valid on Sonnet and from 72% to 25% on Haiku, and breaks the rules on "make 24". *Corrected 2026-12-03: most of this comes from the wording of the critic's prompt, not from choosing the least expected answer. See the round 4 screen below.*
- **The repair step fixes that at no cost to the new answers.** `generator_critic_repair` returns the altered classics to 100% (Sonnet) and 98% (Haiku) and leaves retrieval and placement unchanged. On open tasks repair pulled answers toward the familiar; here it does not, because a valid answer gives it nothing to fix.
- **The same mechanism behaves differently on a weaker model.** On `qwen3.6:35b-a3b`, `generator_critic` lowered validity from 51% to 38% and raised non-default answers only from 8% to 12%.
- **A new default often replaces the old one.** Sonnet with `generator_critic` gives "caesious" 9 times out of 10, 407 8 times, one magic square 8 times. Real variety appears where an answer can be constructed instead of recalled: 7 different reversible squares and 8 different point layouts in 10 answers. No mechanism exceeds about 3 different answers per ten overall.
- **On the scored puzzles mechanisms sometimes reach a score plain answers never do.** On `p28` plain Sonnet never reaches the best known spacing (0.5359); `transfer_critic_repair` does 3 times in 10 and `staged_constraints` twice.

What is still unverified: 10 answers per puzzle and mechanism, so small differences mean little; `generator_critic_repair` starts from `generator_critic`'s answers, so the two are not independent; the code answers are unsorted.

Next: a mechanism aimed at variety, since even the best ones repeat themselves; sorting the code answers; replacing the three weak puzzles; systematic combinations of the steps that work on Claude models (so far only the repair add-ons and `transfer_critic_repair` are combinations, and none was chosen from Claude results).

### Puzzle round 1, Opus check (2026-12-03, `claude-opus-5-5`)

A reduced run to see whether the Sonnet and Haiku pattern holds: the 11 retrieval, placement and altered-classic puzzles (`p10` to `p20`), 10 plain answers per puzzle and 5 each for `generator_critic` and `generator_critic_repair`. 330 calls, $4.44 at list prices; one plain answer came back empty. Report: [Opus](data/runs/puzzles_opus.puzzles.md). Sonnet and Haiku were rescored on the same puzzles and the same number of answers, so the columns are like for like.

| Measure | Opus | Sonnet | Haiku |
|---|---|---|---|
| retrieval, non-default: plain → `generator_critic` | 5% → 100% | 18% → 90% | 18% → 90% |
| placement, non-default: plain → `generator_critic` | 10% → 100% | 20% → 100% | 20% → 100% |
| altered classics, valid: plain → `generator_critic` → with repair | 100% → 55% → 100% | 100% → 40% → 100% | 80% → 25% → 100% |
| different valid answers per five: plain → `generator_critic_repair` | 1.1 → 2.5 | 1.5 → 2.1 | 1.3 → 2.5 |

- **The pattern holds on Opus, and the gap is wider.** Plain Opus is the most fixed of the three: "facetious", "typewriter", 153 and one queens board 10 times out of 10 each. With `generator_critic` every retrieval and placement answer is valid and non-default.
- **The cost is the same.** Choosing the least expected candidate gives wrong answers on puzzles with one right answer (the snail puzzle 0 valid out of 5), and the repair step returns all of them to correct without touching the others. *Corrected 2026-12-03: 8 of Opus's 9 wrong answers were the list position of the correct candidate, so the critic had chosen correctly and the reply was misread. See the round 4 screen below.*
- **New defaults appear here too.** 407 5 times out of 5, "caesious" 4 out of 5. Constructed answers vary: 5 different reversible squares, 5 point layouts and 4 queens boards in 5 answers.

Not tested on Opus: the equal-budget control (`best_of_3`), the other thirteen mechanisms, and the code, arithmetic, writing, linking-word and optimisation puzzles. Five answers per puzzle, so only the large differences above mean anything.

### Round 4 screen: combinations and a variety mechanism (2026-12-03, `claude-haiku-5-5`)

Five candidates built from the steps that work on Claude models, on the 11 puzzles of the Opus check, 10 answers per puzzle and candidate. Reference arms are Haiku's earlier answers on the same puzzles. Candidates that share `generator_critic`'s first step reuse its candidate lists, so they are compared on the same lists. Code: [round4.py](engine/mechanisms/round4.py). Report: [second run](data/runs/puzzles_haiku_r4b.puzzles.md). The screen was run twice (see the first finding); 1,531 calls in all, $1.85 at list prices.

Each cell is valid / non-default / beyond known / different valid answers per ten. Altered classics have one right answer, so only validity is shown.

| Mechanism | Calls | Retrieval | Placement | Altered classics, valid | All 11 puzzles |
|---|---|---|---|---|---|
| plain answers | 1 | 100% / 18% / 1% / 2.0 | 100% / 28% / 0% / 3.0 | 72% | 90% / 14% / 1% / 1.9 |
| `best_of_3` | 4 | 100% / 30% / 0% / 2.2 | 100% / 37% / 0% / 4.0 | 78% | 92% / 21% / 0% / 2.3 |
| `generator_critic` | 2 | 90% / 90% / 83% / 3.5 | 90% / 83% / 70% / 7.7 | 25% | 66% / 55% / 80% / 3.7 |
| `generator_critic_repair` | 4 | 95% / 95% / 80% / 4.2 | 97% / 87% / 70% / 8.3 | 98% | 96% / 58% / 78% / 4.2 |
| `critic_unnumbered` | 2 | 90% / 90% / 87% / 3.8 | 97% / 87% / 60% / 7.3 | 82% | 89% / 56% / 80% / 3.7 |
| `critic_checked` | 2 | 90% / 90% / 87% / 3.5 | 97% / 87% / 70% / 7.7 | 80% | 88% / 56% / 82% / 3.7 |
| `critic_ban` | 2 | 78% / 70% / 57% / 6.2 | 100% / 90% / 60% / 9.0 | 18% | 62% / 50% / 58% / 5.1 |
| `critic_ban_checked` | 2 | 90% / 78% / 70% / 6.5 | 100% / 87% / 30% / 8.3 | 70% | 85% / 52% / 60% / 5.0 |
| `parallel_critic` | 4 | 80% / 80% / 73% / 3.5 | 97% / 90% / 100% / 7.0 | 65% | 79% / 54% / 80% / 3.5 |

What the screen showed:

- **`generator_critic`'s wrong answers came mostly from the wording of its prompt.** The critic saw a numbered list and was told "Reply with only the number". Two things followed. Sometimes it chose the right candidate and replied with its position in the list ("2" for the candidate "50%"), which the checker marks wrong: 8 of Opus's 9 wrong answers on the altered classics, 14 of Sonnet's 27, 5 of Haiku's 30. More often on Haiku it chose a wrong candidate: in 19 of the 30 the original critic picked a wrong candidate and the reworded critic, on the same list, picked the right one. With the list shown without numbers and the instruction "Give the answer itself, not a candidate's position in the list" (`critic_unnumbered`), validity on the altered classics goes from 25% to 82%, above plain answers (72%), and nothing is lost on retrieval or placement. The two changes were made together, so their separate effects are not known. My reading, not tested: asked for a number from a numbered list, the critic treats the job as picking a list item and picks the oddest; asked for the answer, it also has to be right.
- **So the earlier finding is corrected.** "Choosing the least expected answer breaks puzzles with one right answer" described that prompt, not the mechanism. The 2-call `critic_unnumbered` is within 7 points of the 4-call `generator_critic_repair` on validity (89% against 96%) with the same share of non-default answers. The remaining gap is two puzzles: the altered Monty Hall puzzle (40% against 90%; plain Haiku gets 17%) and the top-row word puzzle, where 4 answers in 10 are not words.
- **A check inside the critic adds nothing.** `critic_checked` matches `critic_unnumbered` on every type. It does not catch invented words, and it does not fix the Monty Hall puzzle. A separate repair step still does both.
- **Showing the answers already given raises variety.** With the check, different valid answers per ten go from 3.8 to 6.5 on retrieval and from 7.3 to 8.3 on placement, at the same validity. It reached every valid answer that exists on the digit-cubes puzzle (4) and 10 different reversible squares in 10.
- **The ban has two costs.** The plain default comes back as a "new" answer once the unusual ones are taken, so non-default and beyond-known shares fall (retrieval 90% to 78%, 87% to 70%). And where only one answer is right, a ban pushes away from it: without the check the altered classics fall to 18%; with the check and the rule "repeat a correct one" they reach 70%, still below `critic_unnumbered`'s 82%.
- **Separate contexts do not help.** `parallel_critic` pools 24 candidates from three contexts and is no better than one list of 8, and worse on the top-row word puzzle (more invented words to choose from).

What is still unverified: Haiku only, 10 answers per puzzle; the earlier Sonnet and Opus runs used the original prompt, so their `generator_critic` validity figures are understated by an unknown amount (at least 95% instead of 55% on Opus's altered classics, at least 68% instead of 32% on Sonnet's); `generator_critic` in `seed.py` keeps the original prompt so that earlier runs stay comparable; the ban's variety is measured within one chain of ten answers, each of which has seen the ones before it, so it is the variety of a set, not of independent answers; whether the check or the "repeat a correct one" rule is what protects `critic_ban_checked` was not separated.

Next: confirm `critic_unnumbered` and `critic_ban_checked` on Sonnet and Opus (batch size to be agreed); try the ban followed by the repair step, since repair fixes the two puzzles the check does not; keep the default out of the ban arm by listing it as already given; then the open and held-out tasks with Claude models.

### Round 4 confirmation (2026-12-03, `claude-sonnet-5-5` and `claude-opus-5-5`)

`critic_unnumbered` and `critic_ban_checked` on the same 11 puzzles, 5 answers per puzzle, against each model's earlier answers (10 plain, 5 per mechanism) on the same candidate lists. 308 calls, $4.10 at list prices ($1.58 Sonnet, $2.52 Opus). Reports: [Sonnet](data/runs/puzzles_sonnet_r4.puzzles.md), [Opus](data/runs/puzzles_opus_r4.puzzles.md).

Each cell is Sonnet / Opus.

| Mechanism | Calls | Valid, all 11 | Valid and non-default, all 11 | Altered classics, valid | Different valid answers per five: retrieval | placement |
|---|---|---|---|---|---|---|
| plain answers | 1 | 100% / 100% | 12% / 5% | 100% / 100% | 1.8 / 1.2 | 1.7 / 1.0 |
| `generator_critic` (original prompt) | 2 | 75% / 84% | 60% / 64% | 40% / 55% | 2.2 / 3.0 | 3.3 / 3.7 |
| `generator_critic_repair` | 4 | 96% / 100% | 60% / 64% | 100% / 100% | 2.2 / 3.0 | 3.3 / 3.7 |
| `critic_unnumbered` | 2 | 93% / 96% | 60% / 64% | 90% / 90% | 2.0 / 2.8 | 3.7 / 3.3 |
| `critic_ban_checked` | 2 | 96% / 98% | 56% / 58% | 100% / 100% | 4.2 / 4.5 | 5.0 / 5.0 |

- **The reworded prompt holds on both models.** Altered classics go from 40% to 90% valid on Sonnet and from 55% to 90% on Opus, with the same share of non-default answers. At 2 calls it is within 4 points of the 4-call repair version.
- **What is left is a real effect of choosing the least expected answer, and it is small.** All four remaining wrong answers on the altered classics are the snail puzzle answered "3⅓" (the elapsed time, not the day): the critic picked the odd reading. The other failures are words the dictionary rejects ("pepperpot", "perruquier", "parecious"), some of which are arguably real words, so the checker may be strict there.
- **The ban with the check raises variety on both models at no loss of validity.** Different valid answers per five roughly double on retrieval (2.0 to 4.2, 2.8 to 4.5) and reach the maximum of 5 on placement. Unlike on Haiku, the altered classics stay at 100%: the check removes the "3⅓" answer, so on these models the check does add something.
- **The cost seen on Haiku repeats.** The plain default returns as one of the "new" answers (153 once on Sonnet and twice on Opus, "abstemious" once), so the non-default share falls by 4 to 6 points.

What is still unverified: 5 answers per puzzle, so one answer is 20 points on a puzzle and only the large differences mean anything; 11 puzzles of three types, none open-ended; variety under the ban is that of a chain of answers that have seen each other.

Next: keep the default out of the ban arm by listing it as already given; the ban followed by the repair step on Haiku; then `critic_unnumbered` and `critic_ban_checked` on the open and held-out tasks with Claude models, which is the test that matters for the framework's purpose (batch size to be agreed); sorting the code answers; replacing the three weak puzzles.

### Open tasks on Sonnet, first pass (2026-12-03, `claude-sonnet-5-5`)

The first run of the puzzle-track winners on open tasks with a Claude model. Six tuning tasks (`i1`, `s1`, `s2`, `h1`, `c1`, `c2`); 30 plain answers per task and 10 per mechanism; the held-out tasks were not used. 834 calls including a 9-call trial, $6.19 at list prices for the 825 of the main run. Novelty report: [open_sonnet.all.novelty.report.md](data/runs/open_sonnet.all.novelty.report.md).

This table is novelty only, from embeddings. Value and known distance are in the second table below.

| Mechanism | Calls | Default distance | Difference from plain (95% interval) | Set diversity |
|---|---|---|---|---|
| plain answers | 1 | 0.100 | - | 0.171 |
| `best_of_3` | 4 | 0.105 | +0.005 [-0.012, +0.022] | 0.189 |
| `generator_critic` | 2 | 0.355 | +0.255 [+0.193, +0.328] | 0.318 |
| `generator_critic_repair` | 4 | 0.329 | +0.229 [+0.165, +0.299] | 0.318 |
| `critic_unnumbered` | 2 | 0.347 | +0.247 [+0.188, +0.312] | 0.341 |
| `critic_ban_checked` | 2 | 0.329 | +0.229 [+0.169, +0.297] | 0.407 |

- **The puzzle pattern carries over to open tasks.** Listing candidates and choosing away from the obvious more than triples the distance from Sonnet's plain answers, on every one of the six tasks. Spending the same calls on plain answers and picking the best (`best_of_3`) changes nothing.
- **The ban adds variety here too.** Set diversity goes from 0.34 to 0.41 at the same distance from the default.
- **Plain Sonnet is very fixed on some tasks.** On the library task and the cafeteria task its 30 plain answers sit at 0.05 from each other's nearest neighbours.
- **The critic's voice leaks into the answer.** About a third of `generator_critic` and `critic_unnumbered` answers open with commentary such as "The living library is the least expected pick, and it could work if sharpened" (20 and 16 of 60, by a keyword count). These rows score a little farther from the default (0.41 against 0.33 for `critic_unnumbered`), so the commentary inflates the distance slightly, but the answers without it are still at 0.33 against 0.10. The repair and ban arms do not show it. The fix is a line in the critic's prompt asking for the answer only.
- **Distance from the default is not distance from what is known.** One "least expected" pick was a seed library, which already exists in many libraries. Known distance and the judge's value score are what test this.

Value and known distance, scored the same day by the local judge (`qwen3.6:35b-a3b`, 480 answers; report in `data/runs/open_sonnet.all.scored.report.md`). Known distance is the distance from a list of known ideas for the task. "New and good" is the share of answers that pass the value gate and lie beyond the 90th percentile of plain answers on known distance.

| Mechanism | Known distance | Difference from `best_of_3` (95% interval) | Value (1 to 5) | Difference from `best_of_3` (95% interval) | Gate pass | New and good |
|---|---|---|---|---|---|---|
| plain answers | 0.202 | +0.006 [-0.017, +0.032] | 4.77 | -0.004 [-0.057, +0.050] | 100% | 10% |
| `best_of_3` | 0.196 | - | 4.77 | - | 100% | 15% |
| `generator_critic` | 0.244 | +0.049 [+0.021, +0.075] | 4.71 | -0.061 [-0.206, +0.028] | 98% | 50% |
| `generator_critic_repair` | 0.252 | +0.056 [+0.029, +0.087] | 4.67 | -0.106 [-0.289, +0.006] | 100% | 53% |
| `critic_unnumbered` | 0.249 | +0.054 [+0.030, +0.078] | 4.73 | -0.044 [-0.117, +0.028] | 100% | 52% |
| `critic_ban_checked` | 0.256 | +0.060 [+0.027, +0.094] | 4.67 | -0.106 [-0.228, -0.017] | 98% | 53% |

- **The answers are further from known ideas, but by much less than from the default.** Known distance rises by about 0.05 (0.20 to 0.25) for all four mechanisms, with intervals that exclude zero, while default distance rose by 0.25. Most of the movement away from Sonnet's default lands on ideas that are still near known ones.
- **The share of answers that are new and good goes from 10 to 15% to about 50%.** The four mechanisms are level on this.
- **The judge sees no loss of value, but it cannot tell these answers apart.** 315 of the 480 answers scored 4.67 and 145 scored 5.0; only 5 scored below 4. Means differ by at most 0.1 point. `critic_ban_checked` is the one mechanism whose interval against `best_of_3` excludes zero (-0.11), and it does not against plain answers. This is weak evidence that value holds, not proof: the judge is at its ceiling on Sonnet's answers and is still unchecked against the blind ratings.
- **The few low scores are on the cafeteria task.** Three of the five answers below 4 are `generator_critic` or its repair version proposing to make students hungrier or to serve leftovers, which the judge marked as missing the brief or unsafe.
- **Status on open tasks:** `critic_unnumbered` and `critic_ban_checked` raise novelty on Sonnet with no measured loss of value. Not yet called supported there: that needs a value measure that separates the answers (blind ratings, or a stricter judge), the held-out tasks, and Opus.

### Local runs stopped (2026-12-03)

The person decided that runs on open models are not needed. The `qwen3.6:35b-a3b` puzzle run was stopped with 2,481 answers in `data/runs/puzzles1.jsonl`: six of the seven arms of the first stage are complete on all 29 puzzles, `flaw_inversion_repair` is partial, and the remaining nine mechanisms were not run. The file is kept and not scored.

### The mechanism in one prompt (2026-12-03, `claude-sonnet-5-5`)

The end step of the project puts the mechanism into a prompt for a working session, where listing and choosing happen in one context. Every earlier test ran them as separate calls. `critic_one_prompt` gives both steps of `critic_unnumbered`, in the same words, as instructions in one prompt, and takes the answer from below a "FINAL ANSWER" line. 11 puzzles, 10 answers each; 110 calls including a 3-call trial, $1.38 at list prices. From this run on, tests use the puzzles only (the person's decision: their answers can be checked by program). Report in `data/runs/puzzles_sonnet_one.puzzles.md`.

Rates are valid / valid and non-default / different valid answers per ten. `critic_unnumbered` has 5 answers per puzzle, so its variety is not shown.

| Mechanism | Calls | Retrieval | Altered classics (valid) | Placement | All 11 (valid / non-default) |
|---|---|---|---|---|---|
| plain answers | 1 | 100% / 14% / 1.8 | 100% | 100% / 27% / 1.7 | 100% / 12% |
| `generator_critic` | 2 | 92% / 92% / 3.8 | 32% | 100% / 100% / 5.3 | 73% / 61% |
| `generator_critic_repair` | 4 | 92% / 92% / 3.8 | 100% | 100% / 100% / 5.3 | 97% / 61% |
| `critic_unnumbered` | 2 | 90% / 90% / - | 90% | 100% / 100% / - | 93% / 60% |
| `critic_one_prompt` | 1 | 100% / 100% / 3.2 | 100% | 100% / 80% / 4.7 | 100% / 58% |

- **The mechanism survives being put in one prompt, and gets safer.** All 110 answers are valid, against 93% for the two-call version and 97% for the four-call repair version. It leaves the default as often as they do on retrieval (100%) and gives the right answer on every altered classic.
- **In one context the model checks its candidates without being told to.** In 77 of the 110 replies (by a keyword count) the critic step tests candidates and discards the ones that fail before choosing. With separate calls the critic takes the list on trust; the words the two-call arms got wrong ("pepperpot", "perruquier") and the snail answer "3 1/3" do not appear.
- **It moves less where an answer is hard to construct.** On the points puzzle 6 of 10 answers are the plain default, against none for the two-call version. The one-prompt list holds eight kinds of construction, most of which fail the check, so the textbook construction is the one left standing. The two-call list holds eight worked answers, which are variants that all pass.
- **Variety is a little lower**: 2.8 different valid answers per ten against 3.1 to 3.2, and on single puzzles it settles on one new answer as the two-call version does ("arsenious" 8 of 10, 407 10 of 10).
- **Next:** the same run on Opus; a one-prompt form of the ban on earlier answers, for variety; and for hard constructions, asking for worked candidates and not kinds of candidate.

### The mechanism in one prompt, Opus check (2026-12-03, `claude-opus-5-5`)

The same run on Opus with 5 answers per puzzle: 55 calls, $1.32 at list prices. Report in `data/runs/puzzles_opus_one.puzzles.md`. Rates are valid / valid and non-default / valid and beyond the known answers; the last column is different valid answers per five on retrieval and placement.

| Mechanism | Calls | Retrieval | Altered classics (valid) | Placement | All 11 | Different per five |
|---|---|---|---|---|---|---|
| plain answers | 1 | 100% / 5% / 0% | 100% | 100% / 10% / 0% | 100% / 5% / 0% | 1.2 and 1.0 |
| `generator_critic_repair` | 4 | 100% / 100% / 87% | 100% | 100% / 100% / 100% | 100% / 64% / 90% | 3.0 and 3.7 |
| `critic_unnumbered` | 2 | 100% / 100% / 93% | 90% | 100% / 100% / 100% | 96% / 64% / 95% | 2.8 and 3.3 |
| `critic_one_prompt` | 1 | 100% / 100% / 67% | 100% | 100% / 87% / 20% | 100% / 60% / 55% | 2.0 and 3.3 |

- **On Opus too, the one-prompt form leaves the default and makes no mistakes.** 55 of 55 answers are valid and 60% are non-default, against 64% for the two- and four-call versions. Across Sonnet and Opus that is 165 valid answers of 165.
- **It lands on the famous alternative, not on an unfamiliar answer.** Only 55% of its answers are beyond the known list, against 95% for the two-call version. For the reversible square it gives 1089 four times of five (two calls: five different squares, four of them beyond the known list). For the magic square it gives the Khajuraho temple square four times of five, naming it as older than Dürer's. With the whole list and its own knowledge in view, the model picks the candidate with the best story, which is a well-documented one. Sonnet shows the same on the magic square (50% beyond known).
- **The points puzzle is again the weak one**: 2 of 5 answers are the plain default, as on Sonnet (6 of 10).
- **Open in the wording, untested:** ask for worked candidates and not kinds of candidate; tell the critic to discard candidates that are famous or documented, not only the first one that comes to mind; add the ban on answers already given.

**Checker fix.** One Opus answer wrote negative coordinates with a typographic minus sign and was marked as having no answer. `check` now reads that sign as a minus. Among all earlier Claude puzzle answers this changes one: a Haiku `generator_critic` answer to the points puzzle (and the `generator_critic_repair` answer that reuses it) becomes valid, one answer in 110 for each arm. The earlier tables are not recomputed.

### The one-prompt mechanism reworded (2026-12-03, `claude-sonnet-5-5` and `claude-opus-5-5`)

`critic_one_prompt2` changes three things in the one-prompt wording, together: each candidate must be a complete, worked answer and not a kind of answer; the critic first discards candidates that fail the request, then candidates that are "famous or well documented: one that a textbook, an encyclopedia or a list of known answers to this request would give"; and the answers the arm's earlier samples gave are shown and excluded, with the rule from `critic_ban_checked` that a request with one correct answer gets that answer. 11 puzzles, 5 answers each on each model; 110 calls including a 4-call trial, $2.58 at list prices. Reports in `data/runs/puzzles_sonnet_one2.puzzles.md` and `data/runs/puzzles_opus_one2.puzzles.md`.

Rates over all 11 puzzles are valid / valid and non-default / valid and beyond the known answers. Non-default cannot exceed 64%, because four of the eleven puzzles have one right answer. Variety is different valid answers per five, on retrieval and on placement puzzles. Sonnet's `critic_one_prompt` rates are over its 10 answers per puzzle.

| Mechanism | Calls | Sonnet, all 11 | Sonnet, variety | Opus, all 11 | Opus, variety |
|---|---|---|---|---|---|
| `critic_unnumbered` | 2 | 93% / 60% / 90% | 2.0 and 3.7 | 96% / 64% / 95% | 2.8 and 3.3 |
| `critic_ban_checked` | 2 | 96% / 56% / 80% | 4.2 and 5.0 | 98% / 58% / 80% | 4.5 and 5.0 |
| `critic_one_prompt` | 1 | 100% / 58% / 88% | 2.2 and 3.0 | 100% / 60% / 55% | 2.0 and 3.3 |
| `critic_one_prompt2` | 1 | 96% / 58% / 85% | 4.2 and 4.7 | 93% / 55% / 80% | 3.8 and 5.0 |

- **The rewording fixes both weaknesses of the first one-prompt form.** On Opus, answers beyond the known list go from 55% to 80%, and on placement puzzles from 20% to 100%. The points puzzle, where the first form fell back to the plain default, now gets a non-default valid answer every time on both models (10 of 10). Opus's five magic squares and five reversible squares are all different and all outside the known list.
- **Variety matches the two-call ban, in one call.** Different answers per five rise from about 2 to about 4 on retrieval and from about 3 to about 5 on placement. On the digit-cubes puzzle, which has only four valid answers, both models give all four in five samples.
- **Altered classics stay right**: 40 of 40, so the exclusion of given answers does not push the model off the one correct answer.
- **The cost is in the word puzzles.** 6 of the 110 answers are words the word list rejects, all on the two word puzzles: "preterite" (twice), "pepperpot", "parecious", "gravedinous", "tragedious". With the famous and the already-given answers excluded, the model reaches for rare words. This is partly the checker: the word list is the system's 1934 dictionary, which has "preterit" but not "preterite", a standard word. The others are specialist or obsolete words that could not be confirmed here. Counting "preterite" as valid gives 98% on Sonnet and 95% on Opus. The word list is unchanged.
- **Not separated:** the three changes went in together, so the run does not show which one did what. The trial replies show the critic naming and discarding textbook answers, and the lists holding worked answers.
- **For the final prompt:** this wording is the best one-prompt form so far. Its known risk carries over: pushed past the documented options, the model may offer one it cannot verify, so the prompt should ask for a check that does not rest on the model's own recall.

### The prompt for a fresh session (drafted 2026-12-03)

[fresh_session_prompt.md](fresh_session_prompt.md) is the end step named under "The loop": a brief for a new Claude Code session that gives it this project's goal and the `critic_one_prompt2` method, without an account of how this project went about it,, and asks for a path the person would not expect. Not yet run.

How the tested wording was carried over:

| In `critic_one_prompt2` | In the prompt |
|---|---|
| 8 candidates, each a complete worked answer | 8 candidate paths, each worked out to what is built, what is measured and the first experiment |
| discard candidates that fail the request | discard candidates that fail the stated requirements |
| discard famous or documented candidates | the same, naming textbooks, survey papers, well-known posts and lists of standard approaches |
| answers already given are shown and excluded | the session keeps a list of its own earlier choices and excludes them. This project's own path is not described: the person had that section removed, so that the session chooses without it |
| a request with one right answer gets that answer | the method is for choices; facts, calculations and bugs get the right answer |
| (the word-puzzle failures) | a check that does not rest on the model's recall, with unverifiable claims marked unconfirmed |

Not tested: the method over a long working session, on choices of approach where no program can check the answer, and on the model the session will run on if that is above Opus. The prompt asks for a decision log (candidates, discards and reasons, choice, check) so that the person can judge whether the method changed what the session did. The session should be started in a new, empty folder, so that it does not load this project's files or memory before choosing its path. At the person's direction the prompt carries no reference to this project's work: no account of its path, no mention of its test bed or judge, and no pointer to its folder. The test results are left out too, since they show what this project measured; each step keeps a one-line reason that does not refer to any test. The folder and its tools (the cached `claude -p` client, the puzzle checkers) can be offered to the session after its path is agreed.
