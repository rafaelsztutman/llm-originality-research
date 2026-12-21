Make two changes: show every call a few of your pipeline's own earlier pitches and ask it to beat them, and have the script (not the model) vary the brief on each call. Instruction text such as "be original" does very little on its own.

## 1. Show each call three earlier pitches to beat

Keep a log of the pitches the pipeline produces. On each call, pick three from the log and append this after your existing prompt, as its own paragraph, word for word:

```
Other attempts at this request produced these answers:

Attempt 1:
<pitch from the log>

Attempt 2:
<pitch from the log>

Attempt 3:
<pitch from the log>

Give an answer that beats all of them, not only by small adjustments. It must still fully meet what was asked.

Reply with your final answer only.
```

This costs no extra calls. Seed the log with the pitches you already have: the smart scales and drawer organisers are exactly the answers to beat.

If your calls run in parallel, do not give them all the same last three pitches. Draw three at random from the most recent 50 or so. The window size is my suggestion, so tune it.

## 2. Vary the brief from the script

Write three short lists and have the script pick one item from each at random for every call:

- **Who it is for:** a student with one hob, a cook with arthritis, a household of six, a food-truck owner.
- **A constraint:** no electronics, fits in a cutlery drawer, a set maximum cost to make.
- **A starting task:** proving dough, descaling a kettle, portioning leftovers, cleaning a grater.

Thirty items per list gives 27,000 different briefs, so no two calls in a day need start from the same place.

## 3. If you want to spend more per pitch

- **Raise the thinking effort on Sonnet.** If your setup lets you, this buys more than any prompt text, at a higher price per call.
- **Use fresh drafts for each brief.** Once the briefs differ per call, the strongest version is four calls per pitch: send the brief three times with nothing added, then send it a fourth time with those three answers in the block above. This makes each pitch beat what a plain prompt gives for that brief. It does less for sameness across the day than the log does, so add it second.
- **Add the keep-going paragraph.** It goes between the "beats all of them" sentence and the "Reply with" line, in which case drop "It must still fully meet what was asked" from the first. It usually reaches no further than the drafts alone, but it makes weak answers less likely on smaller models:

```
Do not settle for the first answer that works. Treat it as a baseline and improve on it at least five times before you reply. Stop only when two attempts in a row gain nothing. You may take a risk with one part of your answer: it only needs to be about 70% likely to work. Spend that allowance on the part you would value most if it worked. The rest must fully meet what was asked.
```

## Rules for using the texts

- **Use each text in full.** Shortening the keep-going paragraph loses most of its effect.
- **Leave the 70% as it is.** Lower figures make the output less original, not more.
- **Ask for the final answer only.** Do not ask the model to write out its reasoning at length, and do not set a minimum reply length.
- **Treat a declined call as a limit.** Do not reword the prompt to get past it. Fall back to the simpler text, and cap the tokens each call may use.

## What not to spend effort on

These are common advice and change little:

- Telling the model to think outside the box or to give ideas nobody else would.
- Asking for twenty ideas and picking one.
- Telling it to borrow an idea from another field first.
- Naming the usual answers ("no smart scales") and telling it to avoid them.

## What I can and cannot promise

The beat-the-drafts text is well supported for making one answer leave the set a plain prompt gives. Using the pipeline's own log to make hundreds of runs differ from each other is the nearest application of the same idea, and I have not tested it on your pipeline.

Measure it. Tag each pitch with a product category and count how many of a day's pitches share one, before and after. Whether the new pitches are better, and not only different, is still your call.
