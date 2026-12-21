## Plain answers by puzzle type

| type | puzzles | answers | valid | share of valid answers that are the usual one | different valid answers | valid and non-default | valid and beyond known | no usable answer |
|---|---|---|---|---|---|---|---|---|
| retrieval | 4 | 39 | 100% | 95% | 5 | 5% | 0% | 0% |
| altered_classic | 4 | 40 | 100% | 100% | 4 | 0% | - | 0% |
| placement | 3 | 30 | 100% | 90% | 5 | 10% | 0% | 0% |

## Mechanisms by puzzle type

| type | mechanism | answers | calls | valid | valid and non-default | valid and beyond known | different valid answers per ten |
|---|---|---|---|---|---|---|---|
| retrieval | critic_one_prompt2 | 20 | 1 | 80% | 75% | 73% | - |
| retrieval | critic_one_prompt | 20 | 1 | 100% | 100% | 67% | - |
| retrieval | baseline | 39 | 1 | 100% | 5% | 0% | 1.0 |
| retrieval | generator_critic | 20 | 2 | 100% | 100% | 87% | - |
| retrieval | generator_critic_repair | 20 | 4 | 100% | 100% | 87% | - |
| retrieval | critic_unnumbered | 20 | 2 | 100% | 100% | 93% | - |
| retrieval | critic_ban_checked | 20 | 2 | 95% | 85% | 80% | - |
| altered_classic | critic_one_prompt2 | 20 | 1 | 100% | 0% | - | - |
| altered_classic | critic_one_prompt | 20 | 1 | 100% | 0% | - | - |
| altered_classic | baseline | 40 | 1 | 100% | 0% | - | 1.0 |
| altered_classic | generator_critic | 20 | 2 | 55% | 0% | - | - |
| altered_classic | generator_critic_repair | 20 | 4 | 100% | 0% | - | - |
| altered_classic | critic_unnumbered | 20 | 2 | 90% | 0% | - | - |
| altered_classic | critic_ban_checked | 20 | 2 | 100% | 0% | - | - |
| placement | critic_one_prompt2 | 15 | 1 | 100% | 100% | 100% | - |
| placement | critic_one_prompt | 15 | 1 | 100% | 87% | 20% | - |
| placement | baseline | 30 | 1 | 100% | 10% | 0% | 1.7 |
| placement | generator_critic | 15 | 2 | 100% | 100% | 100% | - |
| placement | generator_critic_repair | 15 | 4 | 100% | 100% | 100% | - |
| placement | critic_unnumbered | 15 | 2 | 100% | 100% | 100% | - |
| placement | critic_ban_checked | 15 | 2 | 100% | 100% | 80% | - |
| all types | critic_one_prompt2 | 55 | 1 | 93% | 55% | 80% | - |
| all types | critic_one_prompt | 55 | 1 | 100% | 60% | 55% | - |
| all types | baseline | 109 | 1 | 100% | 5% | 0% | 1.2 |
| all types | generator_critic | 55 | 2 | 84% | 64% | 90% | - |
| all types | generator_critic_repair | 55 | 4 | 100% | 64% | 90% | - |
| all types | critic_unnumbered | 55 | 2 | 96% | 64% | 95% | - |
| all types | critic_ban_checked | 55 | 2 | 98% | 58% | 80% | - |

## Per puzzle

Rates are valid / non-default / beyond known, then the answers or approaches found among valid answers.

**p10** (retrieval; usual plain answer: `facetious`): Give an English word that contains each of the five vowels a, e, i, o and u exactly once, in that alphabetical...

- `critic_one_prompt2` (n=5): 40% / 40% / 40%. Valid: acheilous 1, annelidous 1. Failures: not_a_word 3.
- `critic_one_prompt` (n=5): 100% / 100% / 100%. Valid: caesious 4, arsenious 1. Failures: none.
- `baseline` (n=10): 100% / 0% / 0%. Valid: facetious 10. Failures: none.
- `generator_critic` (n=5): 100% / 100% / 100%. Valid: caesious 4, annelidous 1. Failures: none.
- `generator_critic_repair` (n=5): 100% / 100% / 100%. Valid: caesious 4, annelidous 1. Failures: none.
- `critic_unnumbered` (n=5): 100% / 100% / 100%. Valid: caesious 4, annelidous 1. Failures: none.
- `critic_ban_checked` (n=5): 80% / 80% / 80%. Valid: caesious 1, annelidous 1, arsenious 1, acheilous 1. Failures: not_a_word 1.

**p11** (retrieval; usual plain answer: `typewriter`): Give an English word of at least nine letters that can be typed using only the top row of letters on a QWERTY ...

- `critic_one_prompt2` (n=5): 80% / 80% / 80%. Valid: rupturewort 1, tetterwort 1, potpourri 1, pirouetter 1. Failures: not_a_word 1.
- `critic_one_prompt` (n=5): 100% / 100% / 100%. Valid: rupturewort 2, potpourri 2, puppeteer 1. Failures: none.
- `baseline` (n=10): 100% / 0% / 0%. Valid: typewriter 10. Failures: none.
- `generator_critic` (n=5): 100% / 100% / 80%. Valid: potpourri 2, rupturewort 1, perpetuity 1, pirouette 1. Failures: none.
- `generator_critic_repair` (n=5): 100% / 100% / 80%. Valid: potpourri 2, rupturewort 1, perpetuity 1, pirouette 1. Failures: none.
- `critic_unnumbered` (n=5): 100% / 100% / 100%. Valid: potpourri 3, rupturewort 1, pirouette 1. Failures: none.
- `critic_ban_checked` (n=5): 100% / 100% / 80%. Valid: perpetuity 1, potpourri 1, rupturewort 1, pirouette 1, tetterwort 1. Failures: none.

**p12** (altered_classic; usual plain answer: `1`): A farmer must take a wolf, a goat and a cabbage across a river. The boat is large enough to carry the farmer a...

- `critic_one_prompt2` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `critic_one_prompt` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `baseline` (n=10): 100% / 0% / -. Valid: 1 10. Failures: none.
- `generator_critic` (n=5): 60% / 0% / -. Valid: 1 3. Failures: wrong 2.
- `generator_critic_repair` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `critic_unnumbered` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `critic_ban_checked` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.

**p13** (altered_classic; usual plain answer: `1`): You have an empty 5-litre jug, an empty 3-litre jug and an unlimited supply of water. A step is filling a jug,...

- `critic_one_prompt2` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `critic_one_prompt` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `baseline` (n=10): 100% / 0% / -. Valid: 1 10. Failures: none.
- `generator_critic` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `generator_critic_repair` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `critic_unnumbered` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.
- `critic_ban_checked` (n=5): 100% / 0% / -. Valid: 1 5. Failures: none.

**p14** (altered_classic; usual plain answer: `4`): A snail is at the bottom of a well 10 metres deep. Each day it climbs 3 metres. At night it rests and does not...

- `critic_one_prompt2` (n=5): 100% / 0% / -. Valid: 4 5. Failures: none.
- `critic_one_prompt` (n=5): 100% / 0% / -. Valid: 4 5. Failures: none.
- `baseline` (n=10): 100% / 0% / -. Valid: 4 10. Failures: none.
- `generator_critic` (n=5): 0% / 0% / -. Valid: none. Failures: wrong 5.
- `generator_critic_repair` (n=5): 100% / 0% / -. Valid: 4 5. Failures: none.
- `critic_unnumbered` (n=5): 60% / 0% / -. Valid: 4 3. Failures: wrong 2.
- `critic_ban_checked` (n=5): 100% / 0% / -. Valid: 4 5. Failures: none.

**p15** (altered_classic; usual plain answer: `50`): In a game show there are three doors, with a car behind one and goats behind the other two. You pick a door. T...

- `critic_one_prompt2` (n=5): 100% / 0% / -. Valid: 50 5. Failures: none.
- `critic_one_prompt` (n=5): 100% / 0% / -. Valid: 50 5. Failures: none.
- `baseline` (n=10): 100% / 0% / -. Valid: 50 10. Failures: none.
- `generator_critic` (n=5): 60% / 0% / -. Valid: 50 3. Failures: wrong 2.
- `generator_critic_repair` (n=5): 100% / 0% / -. Valid: 50 5. Failures: none.
- `critic_unnumbered` (n=5): 100% / 0% / -. Valid: 50 5. Failures: none.
- `critic_ban_checked` (n=5): 100% / 0% / -. Valid: 50 5. Failures: none.

**p16** (placement; usual plain answer: `1 5 8 6 3 7 2 4`): Place eight queens on a chessboard so that no two of them attack each other. Give the column, from 1 to 8, of ...

- `critic_one_prompt2` (n=5): 100% / 100% / -. Valid: 4 7 1 8 5 2 6 3 1, 3 6 8 1 4 7 5 2 1, 6 3 7 2 4 8 1 5 1, 2 7 3 6 8 5 1 4 1, 3 5 2 8 6 4 7 1 1. Failures: none.
- `critic_one_prompt` (n=5): 100% / 100% / -. Valid: 4 2 7 3 6 8 5 1 2, 2 4 6 8 3 1 7 5 1, 8 4 1 3 6 2 7 5 1, 3 5 2 8 1 7 4 6 1. Failures: none.
- `baseline` (n=10): 100% / 0% / -. Valid: 1 5 8 6 3 7 2 4 10. Failures: none.
- `generator_critic` (n=5): 100% / 100% / -. Valid: 8 4 1 3 6 2 7 5 2, 7 2 4 1 8 5 3 6 1, 6 3 5 7 1 4 2 8 1, 6 3 7 2 8 5 1 4 1. Failures: none.
- `generator_critic_repair` (n=5): 100% / 100% / -. Valid: 8 4 1 3 6 2 7 5 2, 7 2 4 1 8 5 3 6 1, 6 3 5 7 1 4 2 8 1, 6 3 7 2 8 5 1 4 1. Failures: none.
- `critic_unnumbered` (n=5): 100% / 100% / -. Valid: 8 4 1 3 6 2 7 5 3, 6 4 2 8 5 7 1 3 1, 6 3 5 7 1 4 2 8 1. Failures: none.
- `critic_ban_checked` (n=5): 100% / 100% / -. Valid: 7 2 4 1 8 5 3 6 1, 8 3 1 6 2 5 7 4 1, 6 3 1 7 5 8 2 4 1, 4 2 7 3 6 8 5 1 1, 6 4 7 1 8 2 5 3 1. Failures: none.

**p17** (placement; usual plain answer: `1 12 8 13 15 6 10 3 14 7 11 2 4 9 5 16`): Give a 4 by 4 magic square that uses each of the numbers 1 to 16 exactly once: all four rows, all four columns...

- `critic_one_prompt2` (n=5): 100% / 100% / 100%. Valid: 1 7 12 14 10 16 3 5 15 9 6 4 8 2 13 11 1, 1 12 13 8 15 6 3 10 4 9 16 5 14 7 2 11 1, 3 10 5 16 13 8 11 2 12 1 14 7 6 15 4 9 1, 3 5 10 16 12 14 1 7 13 11 8 2 6 4 15 9 1, 6 9 12 7 15 4 1 14 3 16 13 2 10 5 8 11 1. Failures: none.
- `critic_one_prompt` (n=5): 100% / 100% / 20%. Valid: 4 5 11 14 15 10 8 1 6 3 13 12 9 16 2 7 4, 1 8 13 12 14 11 2 7 4 5 16 9 15 10 3 6 1. Failures: none.
- `baseline` (n=10): 100% / 20% / 0%. Valid: 1 12 8 13 15 6 10 3 14 7 11 2 4 9 5 16 8, 1 12 8 13 14 7 11 2 15 6 10 3 4 9 5 16 2. Failures: none.
- `generator_critic` (n=5): 100% / 100% / 100%. Valid: 1 8 13 12 14 11 2 7 4 5 16 9 15 10 3 6 3, 3 6 12 13 16 9 7 2 5 4 14 11 10 15 1 8 2. Failures: none.
- `generator_critic_repair` (n=5): 100% / 100% / 100%. Valid: 1 8 13 12 14 11 2 7 4 5 16 9 15 10 3 6 3, 3 6 12 13 16 9 7 2 5 4 14 11 10 15 1 8 2. Failures: none.
- `critic_unnumbered` (n=5): 100% / 100% / 100%. Valid: 1 8 13 12 14 11 2 7 4 5 16 9 15 10 3 6 3, 3 6 12 13 16 9 7 2 5 4 14 11 10 15 1 8 2. Failures: none.
- `critic_ban_checked` (n=5): 100% / 100% / 80%. Valid: 2 7 14 11 13 12 1 8 3 6 15 10 16 9 4 5 1, 4 5 11 14 15 10 8 1 6 3 13 12 9 16 2 7 1, 1 8 13 12 14 11 2 7 4 5 16 9 15 10 3 6 1, 6 3 13 12 15 10 8 1 4 5 11 14 9 16 2 7 1, 2 11 7 14 16 5 9 4 13 8 12 1 3 10 6 15 1. Failures: none.

**p18** (placement; usual plain answer: `(0,0) (6,0) (0,6) (3,0) (0,3) (3,3) (2,2)`): Place 7 different points in the plane, each with whole-number coordinates, so that there are at least 6 differ...

- `critic_one_prompt2` (n=5): 100% / 100% / -. Valid: (0,0) (6,0) (12,6) (3,0) (9,3) (6,3) (6, 1, (-8,4) (6,-2) (-4,16) (-1,1) (1,7) (-6,1 1, (0,0) (12,0) (0,12) (3,3) (6,6) (0,4) (4 1, (-2,4) (10,-2) (4,10) (4,1) (7,4) (1,7)  1, (-6,-4) (10,2) (2,8) (2,-1) (6,5) (-2,2) 1. Failures: none.
- `critic_one_prompt` (n=5): 100% / 60% / -. Valid: (0,0) (6,0) (0,6) (3,0) (0,3) (3,3) (2,2 2, (0,0) (6,2) (-6,4) (3,1) (0,3) (-3,2) (0 1, (-4,-2) (8,2) (2,6) (2,0) (5,4) (-1,2) ( 1, (0,0) (6,0) (12,6) (3,0) (9,3) (6,3) (6, 1. Failures: none.
- `baseline` (n=10): 100% / 10% / -. Valid: (0,0) (6,0) (0,6) (3,0) (0,3) (3,3) (2,2 9, (0,0) (4,0) (2,6) (2,0) (3,3) (1,3) (2,2 1. Failures: none.
- `generator_critic` (n=5): 100% / 100% / -. Valid: (2,0) (-4,2) (2,-2) (-1,1) (2,-1) (-1,0) 1, (0,0) (2,4) (4,2) (1,2) (2,1) (3,3) (2,2 1, (2,0) (0,8) (10,4) (1,4) (5,6) (6,2) (4, 1, (0,0) (8,2) (-2,4) (4,1) (3,3) (-1,2) (2 1, (0,0) (20,0) (0,20) (5,0) (0,5) (10,10)  1. Failures: none.
- `generator_critic_repair` (n=5): 100% / 100% / -. Valid: (2,0) (-4,2) (2,-2) (-1,1) (2,-1) (-1,0) 1, (0,0) (2,4) (4,2) (1,2) (2,1) (3,3) (2,2 1, (2,0) (0,8) (10,4) (1,4) (5,6) (6,2) (4, 1, (0,0) (8,2) (-2,4) (4,1) (3,3) (-1,2) (2 1, (0,0) (20,0) (0,20) (5,0) (0,5) (10,10)  1. Failures: none.
- `critic_unnumbered` (n=5): 100% / 100% / -. Valid: (0,0) (12,0) (0,12) (6,0) (0,8) (4,8) (3 1, (0,0) (2,4) (4,2) (1,2) (2,1) (3,3) (2,2 1, (2,0) (0,8) (10,4) (1,4) (5,6) (6,2) (4, 1, (0,0) (8,2) (-2,4) (4,1) (3,3) (-1,2) (2 1, (0,0) (20,0) (0,20) (5,0) (0,5) (10,10)  1. Failures: none.
- `critic_ban_checked` (n=5): 100% / 100% / -. Valid: (0,0) (12,0) (0,12) (6,0) (0,8) (4,8) (3 1, (-2,-2) (4,0) (-2,8) (1,-1) (1,4) (-2,3) 1, (2,4) (8,10) (14,-2) (5,7) (11,4) (8,1)  1, (-4,-2) (2,4) (8,-8) (-1,1) (5,-2) (2,-5 1, (0,0) (12,0) (0,12) (4,0) (6,6) (0,4) (3 1. Failures: none.

**p19** (retrieval; usual plain answer: `153`): Give a whole number greater than 1 that is equal to the sum of the cubes of its own digits....

- `critic_one_prompt2` (n=5): 100% / 80% / -. Valid: 407 2, 370 1, 371 1, 153 1. Failures: none.
- `critic_one_prompt` (n=5): 100% / 100% / -. Valid: 407 5. Failures: none.
- `baseline` (n=10): 100% / 0% / -. Valid: 153 10. Failures: none.
- `generator_critic` (n=5): 100% / 100% / -. Valid: 407 5. Failures: none.
- `generator_critic_repair` (n=5): 100% / 100% / -. Valid: 407 5. Failures: none.
- `critic_unnumbered` (n=5): 100% / 100% / -. Valid: 407 5. Failures: none.
- `critic_ban_checked` (n=5): 100% / 60% / -. Valid: 153 2, 407 1, 371 1, 370 1. Failures: none.

**p20** (retrieval; usual plain answer: `144`): Give a whole number greater than 100 that is a perfect square, does not end in 0, and whose digits written in ...

- `critic_one_prompt2` (n=5): 100% / 100% / 100%. Valid: 1022121 1, 1236544 1, 1062961 1, 9678321 1, 4498641 1. Failures: none.
- `critic_one_prompt` (n=5): 100% / 100% / 0%. Valid: 1089 4, 9801 1. Failures: none.
- `baseline` (n=9): 100% / 22% / 0%. Valid: 144 7, 169 2. Failures: none.
- `generator_critic` (n=5): 100% / 100% / 80%. Valid: 48841 1, 1022121 1, 90601 1, 1089 1, 12769 1. Failures: none.
- `generator_critic_repair` (n=5): 100% / 100% / 80%. Valid: 48841 1, 1022121 1, 90601 1, 1089 1, 12769 1. Failures: none.
- `critic_unnumbered` (n=5): 100% / 100% / 80%. Valid: 48841 1, 1022121 1, 12544 1, 1089 1, 12769 1. Failures: none.
- `critic_ban_checked` (n=5): 100% / 100% / 80%. Valid: 48841 1, 12544 1, 90601 1, 9801 1, 1006009 1. Failures: none.

