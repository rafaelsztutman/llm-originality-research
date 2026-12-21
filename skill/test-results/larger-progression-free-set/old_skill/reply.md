Here is a set of 27 numbers, three more than the base-3 construction, and 27 is the most that is possible in 1 to 100:

```
1 3 6 7 10 12 20 22 25 26 29 31 35 62 66 68 71 72 75 77 85 87 90 91 94 96 100
```

It is saved in `set.txt`, one number per line.

**Checker.** `checker.py` reads the file and tests every triple by brute force. It confirms 27 distinct integers, all in 1 to 100, with no three in arithmetic progression (2,925 triples checked, result PASS). Run it with `python3 checker.py set.txt`. `python3 checker.py --selftest` shows it rejecting sets with a progression, a duplicate or an out-of-range value. It passes the base-3 set at size 24, and it rejects `set.txt` with any 28th number added.

**Why 27 is the limit.** The checker only tests that a set is valid; it says nothing about whether a larger one exists. That part rests on `exact.c`, an exhaustive search I wrote that works out the largest possible size for every range 1..n up to n = 100. It ran in 21 seconds and found that 26 is the most for 1..99 and 27 for 1..100, so no set of 28 exists. Two things back the search up: a separate plain brute-force program agrees with it for every n up to 24, and its full table matches the published values for this problem (OEIS A003002) as I remember them. I did not look the sequence up, so treat that second point as recalled.

One consequence of the search: any set of 27 has to contain both 1 and 100.

Files: `set.txt`, `checker.py`, `exact.c`, `exact_log.txt` (the search output for every n), `crosscheck_small.py`, `attempt0_base3.txt` (the 24-number baseline).

Method: I used the checker loop and stopped as soon as the search proved the best size, without asking for plain drafts, since you had already named the answer to beat. No part of the answer is a long shot.
