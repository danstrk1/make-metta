# Day 3 -- collapse

match can answer many times. collapse gathers ALL those answers into ONE
list atom: (collapse (match ...)) -> (mango banana chapati). Order is not
guaranteed, so we measure with size-atom, not by reading the list.

## Your turn
Facts given. Write the all-likes rule and ask it.
Then:  python3 tools/check.py week05 --day 3
