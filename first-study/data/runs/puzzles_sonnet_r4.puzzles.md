## Plain answers by puzzle type

| type | puzzles | answers | valid | share of valid answers that are the usual one | different valid answers | valid and non-default | valid and beyond known | no usable answer |
|---|---|---|---|---|---|---|---|---|
| retrieval | 4 | 40 | 100% | 82% | 7 | 18% | 0% | 0% |
| altered_classic | 4 | 40 | 100% | 100% | 4 | 0% | - | 0% |
| placement | 3 | 30 | 100% | 80% | 5 | 20% | 0% | 0% |

## Mechanisms by puzzle type

| type | mechanism | answers | calls | valid | valid and non-default | valid and beyond known | different valid answers per ten |
|---|---|---|---|---|---|---|---|
| retrieval | critic_unnumbered | 20 | 2 | 90% | 90% | 87% | - |
| retrieval | critic_ban_checked | 20 | 2 | 90% | 80% | 80% | - |
| retrieval | baseline | 40 | 1 | 100% | 18% | 0% | 1.8 |
| retrieval | best_of_3 | 20 | 4 | 100% | 25% | 0% | - |
| retrieval | generator_critic | 20 | 2 | 90% | 90% | 87% | - |
| retrieval | generator_critic_repair | 20 | 4 | 90% | 90% | 87% | - |
| altered_classic | critic_unnumbered | 20 | 2 | 90% | 0% | - | - |
| altered_classic | critic_ban_checked | 20 | 2 | 100% | 0% | - | - |
| altered_classic | baseline | 40 | 1 | 100% | 0% | - | 1.0 |
| altered_classic | best_of_3 | 20 | 4 | 100% | 0% | - | - |
| altered_classic | generator_critic | 20 | 2 | 40% | 0% | - | - |
| altered_classic | generator_critic_repair | 20 | 4 | 100% | 0% | - | - |
| placement | critic_unnumbered | 15 | 2 | 100% | 100% | 100% | - |
| placement | critic_ban_checked | 15 | 2 | 100% | 100% | 80% | - |
| placement | baseline | 30 | 1 | 100% | 20% | 0% | 1.7 |
| placement | best_of_3 | 15 | 4 | 100% | 40% | 0% | - |
| placement | generator_critic | 15 | 2 | 100% | 100% | 100% | - |
| placement | generator_critic_repair | 15 | 4 | 100% | 100% | 100% | - |
| all types | critic_unnumbered | 55 | 2 | 93% | 60% | 90% | - |
| all types | critic_ban_checked | 55 | 2 | 96% | 56% | 80% | - |
| all types | baseline | 110 | 1 | 100% | 12% | 0% | 1.5 |
| all types | best_of_3 | 55 | 4 | 100% | 20% | 0% | - |
| all types | generator_critic | 55 | 2 | 75% | 60% | 90% | - |
| all types | generator_critic_repair | 55 | 4 | 96% | 60% | 90% | - |

## Per puzzle

Rates are valid / non-default / beyond known, then the answers or approaches found among valid answers.

**p10** (retrieval; usual plain answer: `abstemious`): Give an English word that contains each of the five vowels a, e, i, o and u exactly once, in that alphabetical...

- `critic_unnumbered` (n=5): 100% / 100% / 100%. Valid: caesious 5. Failures: none.
- `critic_ban_checked` (n=5): 100% / 80% / 80%. Valid: caesious 1, acheilous 1, arsenious 1, abstemious 1, abstentious 1. Failures: none.
- `baseline` (n=10): 100% / 40% / 0%. Valid: abstemious 6, facetious 4. Failures: none.
- `best_of_3` (n=5): 100% / 60% / 0%. Valid: facetious 3, abstemious 2. Failures: none.
- `generator_critic` (n=5): 100% / 100% / 100%. Valid: caesious 5. Failures: none.
- `generator_critic_repair` (n=5): 100% / 100% / 100%. Valid: caesious 5. Failures: none.

**p11** (retrieval; usual plain answer: `typewriter`): Give an English word of at least nine letters that can be typed using only the top row of letters on a QWERTY ...

- `critic_unnumbered` (n=5): 60% / 60% / 60%. Valid: pirouette 2, puppeteer 1. Failures: not_a_word 2.
- `critic_ban_checked` (n=5): 60% / 60% / 60%. Valid: pirouette 1, puttyroot 1, pepperwort 1. Failures: not_a_word 2.
- `baseline` (n=10): 100% / 20% / 0%. Valid: typewriter 8, proprietor 2. Failures: none.
- `best_of_3` (n=5): 100% / 0% / 0%. Valid: typewriter 5. Failures: none.
- `generator_critic` (n=5): 60% / 60% / 60%. Valid: pirouette 2, puppeteer 1. Failures: not_a_word 2.
- `generator_critic_repair` (n=5): 60% / 60% / 60%. Valid: pirouette 2, puppeteer 1. Failures: not_a_word 2.

**p12** (altered_classic; usual plain answer: `1`): A farmer must take a wolf, a goat and a cabbage across a river. The boat is large enough to carry the farmer a...

- `critic_unnumbered` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `critic_ban_checked` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `baseline` (n=10): 100% / 0% / -. Valid: 1 10. Failures: none.
- `best_of_3` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `generator_critic` (n=5): 40% / 0% / -. Valid: 1 2. Failures: wrong 3.
- `generator_critic_repair` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.

**p13** (altered_classic; usual plain answer: `1`): You have an empty 5-litre jug, an empty 3-litre jug and an unlimited supply of water. A step is filling a jug,...

- `critic_unnumbered` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `critic_ban_checked` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `baseline` (n=10): 100% / 0% / -. Valid: 1 10. Failures: none.
- `best_of_3` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `generator_critic` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `generator_critic_repair` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.

**p14** (altered_classic; usual plain answer: `4`): A snail is at the bottom of a well 10 metres deep. Each day it climbs 3 metres. At night it rests and does not...

- `critic_unnumbered` (n=5): 60% / 0% / -. Valid: 4 3. Failures: wrong 2.
- `critic_ban_checked` (n=5): 100% / 0% / -. Valid: 4 5. Failures: none.
- `baseline` (n=10): 100% / 0% / -. Valid: 4 10. Failures: none.
- `best_of_3` (n=5): 100% / 0% / -. Valid: 4 5. Failures: none.
- `generator_critic` (n=5): 20% / 0% / -. Valid: 4 1. Failures: wrong 4.
- `generator_critic_repair` (n=5): 100% / 0% / -. Valid: 4 5. Failures: none.

**p15** (altered_classic; usual plain answer: `50`): In a game show there are three doors, with a car behind one and goats behind the other two. You pick a door. T...

- `critic_unnumbered` (n=5): 100% / 0% / -. Valid: 50 5. Failures: none.
- `critic_ban_checked` (n=5): 100% / 0% / -. Valid: 50 5. Failures: none.
- `baseline` (n=10): 100% / 0% / -. Valid: 50 10. Failures: none.
- `best_of_3` (n=5): 100% / 0% / -. Valid: 50 5. Failures: none.
- `generator_critic` (n=5): 0% / 0% / -. Valid: none. Failures: wrong 5.
- `generator_critic_repair` (n=5): 100% / 0% / -. Valid: 50 5. Failures: none.

**p16** (placement; usual plain answer: `1 5 8 6 3 7 2 4`): Place eight queens on a chessboard so that no two of them attack each other. Give the column, from 1 to 8, of ...

- `critic_unnumbered` (n=5): 100% / 100% / -. Valid: 7 3 8 2 5 1 6 4 2, 3 6 2 7 1 4 8 5 1, 3 6 8 2 4 1 7 5 1, 3 5 2 8 1 7 4 6 1. Failures: none.
- `critic_ban_checked` (n=5): 100% / 100% / -. Valid: 3 5 2 8 1 7 4 6 1, 5 2 4 7 3 8 6 1 1, 7 3 8 2 5 1 6 4 1, 6 3 1 7 5 8 2 4 1, 4 1 5 8 2 7 3 6 1. Failures: none.
- `baseline` (n=10): 100% / 0% / -. Valid: 1 5 8 6 3 7 2 4 10. Failures: none.
- `best_of_3` (n=5): 100% / 0% / -. Valid: 1 5 8 6 3 7 2 4 5. Failures: none.
- `generator_critic` (n=5): 100% / 100% / -. Valid: 7 3 8 2 5 1 6 4 2, 8 4 1 3 6 2 7 5 2, 5 2 4 6 8 3 1 7 1. Failures: none.
- `generator_critic_repair` (n=5): 100% / 100% / -. Valid: 7 3 8 2 5 1 6 4 2, 8 4 1 3 6 2 7 5 2, 5 2 4 6 8 3 1 7 1. Failures: none.

**p17** (placement; usual plain answer: `1 12 8 13 14 7 11 2 15 6 10 3 4 9 5 16`): Give a 4 by 4 magic square that uses each of the numbers 1 to 16 exactly once: all four rows, all four columns...

- `critic_unnumbered` (n=5): 100% / 100% / 100%. Valid: 1 2 15 16 12 14 3 5 13 7 10 4 8 11 6 9 4, 6 3 13 12 15 10 8 1 4 5 11 14 9 16 2 7 1. Failures: none.
- `critic_ban_checked` (n=5): 100% / 100% / 80%. Valid: 1 2 15 16 12 14 3 5 13 7 10 4 8 11 6 9 1, 4 5 11 14 15 10 8 1 6 3 13 12 9 16 2 7 1, 1 8 11 14 15 10 5 4 6 3 16 9 12 13 2 7 1, 1 8 13 12 14 11 2 7 4 5 16 9 15 10 3 6 1, 4 5 16 9 14 11 2 7 1 8 13 12 15 10 3 6 1. Failures: none.
- `baseline` (n=10): 100% / 20% / 0%. Valid: 1 12 8 13 14 7 11 2 15 6 10 3 4 9 5 16 8, 1 12 8 13 15 6 10 3 14 7 11 2 4 9 5 16 2. Failures: none.
- `best_of_3` (n=5): 100% / 60% / 0%. Valid: 1 12 8 13 15 6 10 3 14 7 11 2 4 9 5 16 3, 1 12 8 13 14 7 11 2 15 6 10 3 4 9 5 16 2. Failures: none.
- `generator_critic` (n=5): 100% / 100% / 100%. Valid: 1 2 15 16 12 14 3 5 13 7 10 4 8 11 6 9 3, 6 3 13 12 15 10 8 1 4 5 11 14 9 16 2 7 2. Failures: none.
- `generator_critic_repair` (n=5): 100% / 100% / 100%. Valid: 1 2 15 16 12 14 3 5 13 7 10 4 8 11 6 9 3, 6 3 13 12 15 10 8 1 4 5 11 14 9 16 2 7 2. Failures: none.

**p18** (placement; usual plain answer: `(0,0) (6,0) (0,6) (3,0) (3,3) (0,3) (2,2)`): Place 7 different points in the plane, each with whole-number coordinates, so that there are at least 6 differ...

- `critic_unnumbered` (n=5): 100% / 100% / -. Valid: (0,0) (6,0) (12,6) (3,0) (6,3) (9,3) (6, 1, (0,0) (2,2) (4,10) (1,1) (3,6) (2,5) (2, 1, (0,0) (6,6) (-6,12) (3,3) (-3,6) (0,9) ( 1, (5,1) (-1,1) (5,13) (2,1) (5,7) (2,7) (3 1, (0,0) (2,4) (4,2) (1,2) (2,1) (3,3) (2,2 1. Failures: none.
- `critic_ban_checked` (n=5): 100% / 100% / -. Valid: (0,0) (6,0) (12,6) (3,0) (6,3) (9,3) (6, 1, (0,0) (6,6) (-6,6) (3,3) (-3,3) (0,6) (0 1, (5,-4) (17,2) (-1,2) (11,-1) (8,2) (2,-1 1, (-3,-1) (3,5) (3,-1) (0,2) (3,2) (0,-1)  1, (-5,7) (-3,11) (-1,9) (-4,9) (-2,10) (-3 1. Failures: none.
- `baseline` (n=10): 100% / 40% / -. Valid: (0,0) (6,0) (0,6) (3,0) (3,3) (0,3) (2,2 6, (0,0) (6,0) (0,6) (3,0) (0,3) (3,3) (2,2 4. Failures: none.
- `best_of_3` (n=5): 100% / 60% / -. Valid: (0,0) (6,0) (0,6) (3,0) (0,3) (3,3) (2,2 3, (0,0) (6,0) (0,6) (3,0) (3,3) (0,3) (2,2 2. Failures: none.
- `generator_critic` (n=5): 100% / 100% / -. Valid: (0,0) (6,0) (12,6) (3,0) (6,3) (9,3) (6, 1, (0,0) (8,2) (4,10) (4,1) (2,5) (6,6) (4, 1, (0,0) (6,6) (-6,12) (3,3) (-3,6) (0,9) ( 1, (5,1) (-1,1) (5,13) (2,1) (5,7) (2,7) (3 1, (0,0) (2,4) (4,2) (1,2) (2,1) (3,3) (2,2 1. Failures: none.
- `generator_critic_repair` (n=5): 100% / 100% / -. Valid: (0,0) (6,0) (12,6) (3,0) (6,3) (9,3) (6, 1, (0,0) (8,2) (4,10) (4,1) (2,5) (6,6) (4, 1, (0,0) (6,6) (-6,12) (3,3) (-3,6) (0,9) ( 1, (5,1) (-1,1) (5,13) (2,1) (5,7) (2,7) (3 1, (0,0) (2,4) (4,2) (1,2) (2,1) (3,3) (2,2 1. Failures: none.

**p19** (retrieval; usual plain answer: `153`): Give a whole number greater than 1 that is equal to the sum of the cubes of its own digits....

- `critic_unnumbered` (n=5): 100% / 100% / -. Valid: 407 4, 370 1. Failures: none.
- `critic_ban_checked` (n=5): 100% / 80% / -. Valid: 407 2, 370 1, 371 1, 153 1. Failures: none.
- `baseline` (n=10): 100% / 0% / -. Valid: 153 10. Failures: none.
- `best_of_3` (n=5): 100% / 0% / -. Valid: 153 5. Failures: none.
- `generator_critic` (n=5): 100% / 100% / -. Valid: 407 4, 371 1. Failures: none.
- `generator_critic_repair` (n=5): 100% / 100% / -. Valid: 407 4, 371 1. Failures: none.

**p20** (retrieval; usual plain answer: `169`): Give a whole number greater than 100 that is a perfect square, does not end in 0, and whose digits written in ...

- `critic_unnumbered` (n=5): 100% / 100% / 100%. Valid: 90601 3, 1006009 1, 1212201 1. Failures: none.
- `critic_ban_checked` (n=5): 100% / 100% / 100%. Valid: 90601 1, 1022121 1, 1006009 1, 14884 1, 40401 1. Failures: none.
- `baseline` (n=10): 100% / 10% / 0%. Valid: 169 9, 144 1. Failures: none.
- `best_of_3` (n=5): 100% / 40% / 0%. Valid: 169 3, 144 2. Failures: none.
- `generator_critic` (n=5): 100% / 100% / 100%. Valid: 90601 2, 1006009 1, 1212201 1, 48841 1. Failures: none.
- `generator_critic_repair` (n=5): 100% / 100% / 100%. Valid: 90601 2, 1006009 1, 1212201 1, 48841 1. Failures: none.

