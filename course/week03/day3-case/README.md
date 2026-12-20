# Day 3 -- case matches a value

(case $x ((pat1 val1) (pat2 val2) ($fallback val3))) tries each pattern in
order; the first that fits wins. A bare $other pattern fits anything, so it
is your default. Works on symbols and on numbers.

## Your turn
grade and grade(a) are given. Write pick and the rest.
Then:  python3 tools/check.py week03 --day 3
