# Day 3 -- Find facts with match

Previously on: `!` evaluates an expression. Cold open: how can one question
retrieve only the facts that fit?

The machine keeps your facts in a space called &self. match looks for facts
that fit a shape. $c is a hole: "anything, and call it c".

    !(match &self (color sky $c) $c)

means: find (color sky something), and answer with that something.
The last part says what to answer. Holes can go anywhere:
(match &self (color $thing red) $thing) asks "what is red?"

## Your turn
The facts are written. Write the three questions in exercise.metta.
Then run:  python3 tools/check.py week01 --day 3
