Here is a set of 27 numbers, three more than the base-3 construction, and 27 is the largest size possible in 1..100:

```
1 3 6 7 10 12 20 22 25 26 29 31 35 62 66 68 71 72 75 77 85 87 90 91 94 96 100
```

It is saved in `set.txt`, one number per line. The checker `check.py` passes it: 27 distinct integers, all in 1..100, no three in arithmetic progression (tested by two independent methods that agree), and no number in 1..100 can be added without creating one. Run it with `python3 check.py set.txt`.

How I got there, each step run through the checker:

| Attempt | Method | Size |
|---|---|---|
| 1 | base-3 construction (your baseline) | 24 |
| 2 | randomized greedy, about 147,000 restarts | 25 |
| 3 | local search from the greedy set | 26 |
| 4 | exhaustive search (`exact.c`) | 27 |

You cannot get 28. The exhaustive search works up from n = 1, and for each n it either finds a larger set or tries every possibility and finds none. It found none of size 27 in 1..99 and none of size 28 in 1..103; the first interval that holds 28 is 1..104. The whole run takes about 30 seconds, and the log is in `exact104.log`.

What the claims rest on: the set itself is verified by `check.py`. The claim that 27 is the maximum rests on `exact.c`, which the checker does not test; its results for every n up to 104 match the published values for this problem as I recall them, which I did not look up.

I skipped the plain-draft step because you had already named the answer to beat, and stopped at 27 because the search shows it cannot be improved.

Files are in the outputs folder:
- set.txt
- check.py
- exact.c
- attempts.py
- exact104.log
- check.log
