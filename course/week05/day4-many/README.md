# Day 4 -- many answers

match already returns many answers when many facts fit. A rule whose body
is a match returns them all: !(foods) answers every food amina likes.
Combine that with superpose of a literal list and you control both
directions of "many".

## Your turn
Facts, foods rule and its query are given. Write spread-list and ask it.
Then:  python3 tools/check.py week05 --day 4
