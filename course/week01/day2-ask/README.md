# Day 2 -- ! means "work this out"

Previously on: Day 1 stored words, numbers, and expressions as atoms. Cold
open: why does `(+ 40 2)` stay silent until you add `!`?

! is how you ask. (+ 2 3) on its own is just data. !(+ 2 3) is a question,
and the machine answers 5. The operator comes first: (+ 2 3), (* 6 7).
Questions can nest: !(* 4 (+ 1 2)) asks "4 times (1 plus 2)".

## Your turn
Write the five ! lines in exercise.metta. Question 1 is done for you.
Then run:  python3 tools/check.py week01 --day 2
