Two changes do most of the work, and both fit in one call per pitch: make the model discard its familiar ideas before it answers, and show every call what the earlier calls already pitched.

## 1. Append this to the prompt

Put it after your brief as its own paragraph, word for word. Shortened versions lose most of the effect.

```
Before you reply, work in two steps.

Step 1. Generate 8 candidate answers, as different from each other as possible. Each candidate must be a complete, worked answer, not a kind of answer or a method. Do not judge them.

Step 2. Act as a critic. Check each candidate against every requirement of the request and discard every candidate that fails. Then discard every candidate that is famous or well documented: one that a textbook, an encyclopedia or a list of known answers to this request would give. From what is left, choose the candidate a well-read person would least expect, and sharpen it into your answer. If nothing is left, generate more candidates and repeat. If the request has only one correct answer, give it; never give an answer that fails the request.

Reply with your final answer only.
```

## 2. Show each call the pitches already written

The text above moves Sonnet off the smart scale, but run a few hundred times on its own it settles on a new favourite and repeats that. Keep a log with one line per pitch (the gadget and what it does). The first call uses the text above; every later call uses this version, with the log filled in:

```
These answers have already been given:
- <earlier pitch 1, one line>
- <earlier pitch 2, one line>

Before you reply, work in two steps.

Step 1. Generate 8 candidate answers, as different from each other and from the answers already given as possible. Each candidate must be a complete, worked answer, not a kind of answer or a method. Do not judge them.

Step 2. Act as a critic. Check each candidate against every requirement of the request and discard every candidate that fails. Then discard every candidate that is famous or well documented: one that a textbook, an encyclopedia or a list of known answers to this request would give, and every candidate that has already been given. From what is left, choose the candidate a well-read person would least expect, and sharpen it into your answer. If nothing is left, generate more candidates and repeat. If the request has only one correct answer, give it, even when it has already been given; never give an answer that fails the request.

Reply with your final answer only.
```

This means the calls run as a chain, each one seeing the lines from all the calls before it, and not all at once. The text is built around the full list. If the log grows past what you want to pay for, trimming it to the most recent few hundred lines is my suggestion and is untested.

## 3. Two changes to the setup

- **Vary the brief from your script.** For each call, have the code (not the model) draw a different user, kitchen moment or constraint and add it to the brief: someone cooking one-handed, a student whose only heat source is a kettle; washing up, storing leftovers; no electronics, one moving part at most. This combines with the log.
- **Raise the thinking effort if the budget allows.** It buys more than any prompt text, at a higher price, so try it on a handful of calls and look at the cost before switching the whole run. If thinking is turned off in your calls, turn it on: the text asks for work before the reply, and the model needs room to do it.

## Is more than one call per pitch worth it?

Mostly not. The multi-call version is to get three plain pitches from the unchanged brief, then make a fourth call that has to beat them. For open-ended work like pitches it leaves the usual answers about as far behind as the one-call text does, at four times the calls. If you want to compare the two, this is the fourth call's text:

```
Other attempts at this request produced these answers:

Attempt 1:
<draft 1>

Attempt 2:
<draft 2>

Attempt 3:
<draft 3>

These answers have already been given:
- <earlier pitch 1, one line>
- <earlier pitch 2, one line>

Give an answer that beats all of the attempts, not only by small adjustments, and that differs from every answer already given. It must still fully meet what was asked.

Reply with your final answer only.
```

Two uses of extra calls to avoid:

- **One call that generates and a second that judges.** A critic handed a list from another call takes it on trust and lets weak candidates through. Keep listing and choosing in the same call.
- **Several plain calls, then pick the best.** That picks the best of the same samey set.

## What to leave out

These are common advice and change little: telling the model to be creative or think outside the box, asking it to name the obvious idea and then avoid it, asking for an idea from another field first, and brainstorming a long list and picking the best.

## Two cautions

- Pushed away from familiar products, the model sometimes pitches something that cannot work physically, or that is already on sale under a name it does not know. "Well known" is judged from the model's memory and not from the market, so check a sample by hand or by search.
- Keep "Reply with your final answer only", do not ask for the reasoning to be written out, and do not set a minimum length: Claude's safety check may decline such calls. Cap the output tokens per call. If a call is declined, fall back to your plain prompt for that pitch and do not reword the text to get past the check.

This is the one-call setup, with no drafts needed. I have not run it on your brief: before switching over, generate 30 pitches each way and count how many distinct kinds of gadget each set contains.
