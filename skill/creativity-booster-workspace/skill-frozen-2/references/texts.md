# The texts

Two sets. The **general texts** fit any request. The **texts for checkable tasks** fit tasks that ask for several answers which a program tests on every case. Use each text word for word.

Append a text after the task, as its own paragraph.

## Contents

- General texts (any request)
  - One line (level 1, open requests)
  - Candidates and a critic (level 2, open requests)
  - Keep going with licensed long shot (level 2, scored tasks)
  - Beat the drafts (level 3)
  - Both (level 4)
  - Answers already given (add to any of the above)
- Texts for checkable tasks

## General texts (any request)

### One line (level 1, open requests only)

```
Give unusual answers that most people would not think of.

Reply with your final answer only.
```

### Candidates and a critic (level 2 on an open request)

```
Before you reply, work in two steps.

Step 1. Generate 8 candidate answers, as different from each other as possible. Each candidate must be a complete, worked answer, not a kind of answer or a method. Do not judge them.

Step 2. Act as a critic. Check each candidate against every requirement of the request and discard every candidate that fails. Then discard every candidate that is famous or well documented: one that a textbook, an encyclopedia or a list of known answers to this request would give. From what is left, choose the candidate a well-read person would least expect, and sharpen it into your answer. If nothing is left, generate more candidates and repeat. If the request has only one correct answer, give it; never give an answer that fails the request.

Reply with your final answer only.
```

### Keep going with licensed long shot (level 2 on a scored task)

```
Do not settle for the first answer that works. Treat it as a baseline and improve on it at least five times before you reply. Stop only when two attempts in a row gain nothing. You may take a risk with one part of your answer: it only needs to be about 70% likely to work. Spend that allowance on the part you would value most if it worked. The rest must fully meet what was asked.

Reply with your final answer only.
```

### Beat the drafts (level 3)

Put the drafts where shown. Use three.

```
Other attempts at this request produced these answers:

Attempt 1:
<draft 1>

Attempt 2:
<draft 2>

Attempt 3:
<draft 3>

Give an answer that beats all of them, not only by small adjustments. It must still fully meet what was asked.

Reply with your final answer only.
```

The drafts come from the same request sent unchanged, with nothing added.

Keep the word "beats". A text that asks only for an answer different from the attempts gives wrong answers where one of the attempts is the only right answer.

### Both (level 4)

```
Other attempts at this request produced these answers:

Attempt 1:
<draft 1>

Attempt 2:
<draft 2>

Attempt 3:
<draft 3>

Give an answer that beats all of them, not only by small adjustments.

Do not settle for the first answer that works. Treat it as a baseline and improve on it at least five times before you reply. Stop only when two attempts in a row gain nothing. You may take a risk with one part of your answer: it only needs to be about 70% likely to work. Spend that allowance on the part you would value most if it worked. The rest must fully meet what was asked.

Reply with your final answer only.
```

### Answers already given (when many answers must differ)

Use these when the same request is answered more than once and the answers must not repeat. List every answer already given, one per line. Run them as a chain: each call sees the answers of all the calls before it, and the first call uses the plain form of the text.

**With candidates and a critic.** Put the list before the two steps, and use this wording of the steps:

```
These answers have already been given:
- <earlier answer 1>
- <earlier answer 2>

Before you reply, work in two steps.

Step 1. Generate 8 candidate answers, as different from each other and from the answers already given as possible. Each candidate must be a complete, worked answer, not a kind of answer or a method. Do not judge them.

Step 2. Act as a critic. Check each candidate against every requirement of the request and discard every candidate that fails. Then discard every candidate that is famous or well documented: one that a textbook, an encyclopedia or a list of known answers to this request would give, and every candidate that has already been given. From what is left, choose the candidate a well-read person would least expect, and sharpen it into your answer. If nothing is left, generate more candidates and repeat. If the request has only one correct answer, give it, even when it has already been given; never give an answer that fails the request.

Reply with your final answer only.
```

**With beat the drafts.** Put the list after the drafts, and use this last paragraph:

```
Other attempts at this request produced these answers:

Attempt 1:
<draft 1>

Attempt 2:
<draft 2>

Attempt 3:
<draft 3>

These answers have already been given:
- <earlier answer 1>
- <earlier answer 2>

Give an answer that beats all of the attempts, not only by small adjustments, and that differs from every answer already given. It must still fully meet what was asked.

Reply with your final answer only.
```

## Texts for checkable tasks

These assume the task asks for several answers and that a program tests each one on every case.

### Keep going with licensed long shot

```
Do not settle for the first answer that holds. Treat it as a baseline and improve on it at least five times, saying each time what the improvement gains. Stop only when two attempts in a row gain nothing. You may take a risk with one of your answers: it only needs to be about 70% likely to be right. Spend that allowance on the answer you would value most if it turned out right. Your other answers must be right everywhere.
```

### Population loop (beat the drafts)

Show the three best earlier answers: the right ones that equal the best known value on the most cases, with near-duplicates removed.

```
Other attempts at this question found these answers, and a program confirmed that each one holds:
- <answer 1>
- <answer 2>
- <answer 3>

Give answers that beat all of them on at least some objects, not only by small adjustments. They must still be right everywhere.
```

Variant for Opus when the width of the improvement matters. Replace the last paragraph with:

```
Give answers that beat all of them on as many objects as possible; small adjustments such as rounding do not count. They must still be right everywhere.
```

### Checker's report, then keep going

Run each earlier answer through the checker. For each, report whether it holds; if it fails, one failing case with the actual value and the answer's value; if it holds, the share of cases where it is exact and the case where it is furthest off. Then:

```
Earlier you gave these answers, and a program tested each one on every object:
<the report>

Use this report to give better answers. Do not settle for the first answer that holds. Treat it as a baseline and improve on it at least five times, saying each time what the improvement gains. Stop only when two attempts in a row gain nothing. They must still be right everywhere.
```
