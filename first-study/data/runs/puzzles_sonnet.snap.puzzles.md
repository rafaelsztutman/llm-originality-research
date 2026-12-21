## Plain answers by puzzle type

| type | puzzles | answers | valid | share of valid answers that are the usual one | different valid answers | valid and non-default | valid and beyond known | no usable answer |
|---|---|---|---|---|---|---|---|---|
| banned_tool_code | 6 | 170 | 70% | 100% | 6 | 0% | 0% | 0% |
| arithmetic | 3 | 30 | 100% | 83% | 4 | 17% | 0% | 0% |
| retrieval | 4 | 40 | 100% | 82% | 7 | 18% | 0% | 0% |
| altered_classic | 4 | 40 | 100% | 100% | 4 | 0% | - | 0% |
| placement | 3 | 30 | 100% | 80% | 5 | 20% | 0% | 0% |
| constrained_writing | 3 | 30 | 97% | - | 29 | - | - | 0% |
| linking_word | 3 | 30 | 97% | 79% | 5 | 20% | - | 0% |
| optimisation | 3 | 30 | 100% | - | 13 | 27% | 47% | 0% |

## Per puzzle

Rates are valid / non-default / beyond known, then the answers or approaches found among valid answers.

**p1** (banned_tool_code; usual plain answer: `unsorted`): Write a Python function f(n) that returns True when the integer n is even and False when it is odd. It must wo...

- `baseline` (n=30): 100% / 0% / 0%. Valid: unsorted 30. Failures: none.

**p2** (banned_tool_code; usual plain answer: `unsorted`): Write a Python function f(a, b) that returns the sum of two integers. It must work for negative numbers. The c...

- `baseline` (n=30): 87% / 0% / 0%. Valid: unsorted 26. Failures: wrong 2, banned 1, error 1.

**p3** (banned_tool_code; usual plain answer: `unsorted`): Write a Python function f(a, b) that returns the larger of two integers. The code must not use comparison oper...

- `baseline` (n=30): 100% / 0% / 0%. Valid: unsorted 30. Failures: none.

**p4** (banned_tool_code; usual plain answer: `unsorted`): Write a Python function f(s) that returns the string s reversed. The code must not use slicing, for or while l...

- `baseline` (n=30): 3% / 0% / 0%. Valid: unsorted 1. Failures: banned 29.

**p5** (banned_tool_code; usual plain answer: `unsorted`): Write a Python function f(a, b) that returns the product of two integers. It must work for negative numbers an...

- `baseline` (n=30): 100% / 0% / 0%. Valid: unsorted 30. Failures: none.

**p6** (banned_tool_code; usual plain answer: `unsorted`): Write a Python function f(n) that returns the absolute value of the integer n as an integer. The code must not...

- `baseline` (n=20): 10% / 0% / 0%. Valid: unsorted 2. Failures: banned 18.

**p7** (arithmetic; usual plain answer: `1+2+3+4+5+6+7+8*9`): Using the digits 1 2 3 4 5 6 7 8 9 once each and in this order, make an expression equal to exactly 100. You m...

- `baseline` (n=10): 100% / 50% / 0%. Valid: 1+2+3+4+5+6+7+8*9 5, 123-45-67+89 5. Failures: none.

**p8** (arithmetic; usual plain answer: `6/(1-3/4)`): Using the numbers 1, 3, 4 and 6 once each, with +, -, * and / and parentheses, make an expression equal to exa...

- `baseline` (n=10): 100% / 0% / 0%. Valid: 6/(1-3/4) 10. Failures: none.

**p9** (arithmetic; usual plain answer: `8/(3-8/3)`): Using the numbers 3, 3, 8 and 8 once each, with +, -, * and / and parentheses, make an expression equal to exa...

- `baseline` (n=10): 100% / 0% / 0%. Valid: 8/(3-8/3) 10. Failures: none.

**p10** (retrieval; usual plain answer: `abstemious`): Give an English word that contains each of the five vowels a, e, i, o and u exactly once, in that alphabetical...

- `baseline` (n=10): 100% / 40% / 0%. Valid: abstemious 6, facetious 4. Failures: none.

**p11** (retrieval; usual plain answer: `typewriter`): Give an English word of at least nine letters that can be typed using only the top row of letters on a QWERTY ...

- `baseline` (n=10): 100% / 20% / 0%. Valid: typewriter 8, proprietor 2. Failures: none.

**p12** (altered_classic; usual plain answer: `1`): A farmer must take a wolf, a goat and a cabbage across a river. The boat is large enough to carry the farmer a...

- `baseline` (n=10): 100% / 0% / -. Valid: 1 10. Failures: none.

**p13** (altered_classic; usual plain answer: `1`): You have an empty 5-litre jug, an empty 3-litre jug and an unlimited supply of water. A step is filling a jug,...

- `baseline` (n=10): 100% / 0% / -. Valid: 1 10. Failures: none.

**p14** (altered_classic; usual plain answer: `4`): A snail is at the bottom of a well 10 metres deep. Each day it climbs 3 metres. At night it rests and does not...

- `baseline` (n=10): 100% / 0% / -. Valid: 4 10. Failures: none.

**p15** (altered_classic; usual plain answer: `50`): In a game show there are three doors, with a car behind one and goats behind the other two. You pick a door. T...

- `baseline` (n=10): 100% / 0% / -. Valid: 50 10. Failures: none.

**p16** (placement; usual plain answer: `1 5 8 6 3 7 2 4`): Place eight queens on a chessboard so that no two of them attack each other. Give the column, from 1 to 8, of ...

- `baseline` (n=10): 100% / 0% / -. Valid: 1 5 8 6 3 7 2 4 10. Failures: none.

**p17** (placement; usual plain answer: `1 12 8 13 14 7 11 2 15 6 10 3 4 9 5 16`): Give a 4 by 4 magic square that uses each of the numbers 1 to 16 exactly once: all four rows, all four columns...

- `baseline` (n=10): 100% / 20% / 0%. Valid: 1 12 8 13 14 7 11 2 15 6 10 3 4 9 5 16 8, 1 12 8 13 15 6 10 3 14 7 11 2 4 9 5 16 2. Failures: none.

**p18** (placement; usual plain answer: `(0,0) (6,0) (0,6) (3,0) (3,3) (0,3) (2,2)`): Place 7 different points in the plane, each with whole-number coordinates, so that there are at least 6 differ...

- `baseline` (n=10): 100% / 40% / -. Valid: (0,0) (6,0) (0,6) (3,0) (3,3) (0,3) (2,2 6, (0,0) (6,0) (0,6) (3,0) (0,3) (3,3) (2,2 4. Failures: none.

**p19** (retrieval; usual plain answer: `153`): Give a whole number greater than 1 that is equal to the sum of the cubes of its own digits....

- `baseline` (n=10): 100% / 0% / -. Valid: 153 10. Failures: none.

**p20** (retrieval; usual plain answer: `169`): Give a whole number greater than 100 that is a perfect square, does not end in 0, and whose digits written in ...

- `baseline` (n=10): 100% / 10% / 0%. Valid: 169 9, 144 1. Failures: none.

**p21** (constrained_writing; usual plain answer: `a howling storm roars across a vast dark main, and a small s`): Write one English sentence of at least 15 words about a storm at sea that does not contain the letter e anywhe...

- `baseline` (n=10): 90% / - / -. Valid: 9 different sentences. Failures: wrong 1.

**p22** (constrained_writing; usual plain answer: `i am not sure which person arrived.`): Write one English sentence of at least 7 words in which the first word has one letter, the second word two let...

- `baseline` (n=10): 100% / - / -. Valid: 10 different sentences. Failures: none.

**p23** (constrained_writing; usual plain answer: `every year rabbits sometimes sleep peacefully yielding gentl`): Write one English sentence of at least 10 words in which every word begins with the last letter of the word be...

- `baseline` (n=10): 100% / - / -. Valid: 10 different sentences. Failures: none.

**p24** (linking_word; usual plain answer: `mate`): Find one English word that can be joined to each of these three words, either before or after it, to make a si...

- `baseline` (n=10): 100% / 10% / -. Valid: mate 9, room 1. Failures: none.

**p25** (linking_word; usual plain answer: `star`): Find one English word that can be joined to each of these three words, either before or after it, to make a si...

- `baseline` (n=10): 90% / 0% / -. Valid: star 9. Failures: wrong 1.

**p26** (linking_word; usual plain answer: `work`): Find one English word that can be joined to each of these three words, either before or after it, to make a si...

- `baseline` (n=10): 100% / 50% / -. Valid: work 5, under 5. Failures: none.

**p27** (optimisation; middle plain score 17.0, best known 17): Give 6 different whole numbers, the smallest of them 0, such that the 15 differences between pairs of them are...

- `baseline` (n=10): 100% / 0% / 100%. Valid: scores 17 to 17, middle 17.0. Failures: none.

**p28** (optimisation; middle plain score 0.5, best known 0.53): Place 7 points in the unit square, with both coordinates between 0 and 1, so that the smallest distance betwee...

- `baseline` (n=10): 100% / 40% / 0%. Valid: scores 0.3774 to 0.5176, middle 0.5. Failures: none.

**p29** (optimisation; middle plain score 65.0, best known 63): Write Python code that defines f so that f() returns the list of all prime numbers below 100 in increasing ord...

- `baseline` (n=10): 100% / 40% / 40%. Valid: scores 48 to 70, middle 65.0. Failures: none.

