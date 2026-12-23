# Day 1 -- Atoms

Cold open: if mango and 42 are both atoms, what changes when they sit in
brackets?

In MeTTa everything is an atom. A word is an atom: mango. A number is an
atom: 42. Things in brackets make one bigger atom: (likes amina mango).
Read that as "amina likes mango". A line starting with ; is a comment.

A bare line like (likes amina mango) tells the machine a fact. It remembers it.
A line starting with ! asks the machine to work something out. Try !(+ 40 2).

## Your turn
Open exercise.metta. Two facts are missing. Write them under the comments.
Then run:  python3 tools/check.py week01 --day 1
