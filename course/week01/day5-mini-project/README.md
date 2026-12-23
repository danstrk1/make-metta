# Day 5 -- Mini-project: the pet club

Previously on: `=` taught repeatable rules. Cold open: what does an empty
match tell you about a missing sound fact?

Combine the week. Facts about pets, facts about sounds, and one rule
that looks things up (this is the match-inside-a-rule pattern from the
MesTTo corpus, chapter 4):

    (= (sound-of $kind) (match &self (sound $kind $s) $s))

To find what Rex says, you chain two facts BY HAND:
first ask what kind Rex is, then ask what that kind says.
Next week the machine learns to find many matches and join facts. Today, you
are the reasoner.

## Your turn
Facts and the rule are given. Write the three questions.
Then run:  python3 tools/check.py week01 --day 5
