# Day 1 -- match returns MANY answers

In week 1 each query had one answer. But match finds EVERY fact that fits.
If amina likes three foods, (match &self (likes amina $f) $f) answers all
three. The hole can sit in other places too: (likes $p chapati) asks
"who likes chapati?" and answers every person who does.

## Your turn
Facts are given. Write the two queries.
Then:  python3 tools/check.py week02 --day 1
