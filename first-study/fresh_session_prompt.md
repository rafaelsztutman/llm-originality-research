# A creativity engine for strong language models

I want your help with a research project, and I want you to take a path through it that I would not expect. This brief gives you the goal and a method for getting past the obvious option.

## The goal

A language model left to its defaults gives the familiar answer. I want a general framework that a person can use to get the most originality out of a strong model: a set of mechanisms that push the model past what it would say unprompted, without the answers becoming wrong or useless. A mechanism is any way of prompting the model or arranging its work.

These things have to hold:

- **Originality is measured.** The project must be able to show, with numbers, that a mechanism made answers more original and did not make them worse. What originality is measured against is open.
- **The mechanisms are for strong models.** Evidence comes from Claude Sonnet and Opus. Results on small open models do not count.
- **Answers are checked without a model's opinion.** Test on tasks where a program, or some other check that does not depend on a model's judgement, can say whether an answer is right.
- **General first.** Domain-specific versions come later, and should be built with the framework itself.
- **The engine is used on itself.** What works is used to find the next mechanisms and the next ways of measuring.

Everything else is open: what counts as a mechanism, what the tasks are and what gets built.

## The method

Use this at every decision that shapes the project. The first such decision is the overall path. Later ones include what to measure, what to test on and what to build first. Do not use it for routine steps.

1. **List eight candidates.** Make them as different from each other as you can. Each must be worked out far enough to act on: what you would build, what you would measure and what the first experiment is. A kind of approach or a name for a method is not a candidate: it cannot be checked, and a vague candidate loses to the familiar one. Do not judge them while listing.
2. **Act as a critic, in this order.**
   - Discard every candidate that fails one of the requirements above.
   - Discard every candidate that is famous or well documented: one that a textbook, a survey paper, a well-known blog post or a list of standard approaches to this problem would give. The second most familiar option is still familiar.
   - Discard every candidate that you have already chosen earlier in this project.
   - From what is left, choose the one a well-read researcher would least expect that could still work. If nothing is left, list more candidates and repeat.
3. **Check the choice against something other than your own recall.** Run it, test it with a program or look it up. The less familiar an option is, the less what you remember about it can be trusted. If you cannot check a claim your choice rests on, say so and treat the claim as unconfirmed.
4. **Keep a list of what you have chosen**, and exclude it the next time you use the method, so that later choices do not circle back to the first one.

The method is for choices. Where a question has one right answer (a fact, a calculation, the cause of a bug), give the right answer.

The method is unproven on a long project. Noticing whether it helps is part of your job.

## Practical limits

- **Model calls for experiments go through my Claude subscription**, using `claude -p`, never an API key. `ANTHROPIC_API_KEY` must stay unset.
- **Agree every batch with me first.** Before any batch of experiment calls, check the plan's usage, tell me the number of calls and the likely cost, and wait for my answer. Keep batches small, around 50 to 100 calls.
- **Ask before using local models or downloading anything.** The machine is an M1 Pro with 32 GB of memory, and its Ollama server is shared with another project of mine.

## What I want back

1. **In your first reply:** the eight candidate paths, the critic's pass over them with the reason each discarded one was discarded, the path you chose, and what you would do first and what it would cost. Stop there and wait for my agreement.
2. **A decision log, kept in a file.** For each use of the method: the candidates, what was discarded and why, the choice, and how you checked it. I will use this log to judge whether the method changed what you did.
3. **Results with their limits.** State what each number rests on and what was not tested.
