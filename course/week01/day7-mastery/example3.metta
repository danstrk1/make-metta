; Break | Concept and vocabulary: match across facts in the current space.
; PREDICT: Does this mastery space contain a pet named Luna?
; Run: python3 tools/check.py week01 --examples --day 7
; NEXT: Week 2 turns one match into many answers.
!(match &self (pet luna $kind) $kind)
; ANSWER: No results.
; WHY: The space contains Nala, not Luna.