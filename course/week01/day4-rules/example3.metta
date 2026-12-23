; Break | Concept and vocabulary: match over facts in the current space.
; PREDICT: What sound is recorded for dog before the pet-club facts arrive?
; Run: python3 tools/check.py week01 --examples --day 4
; NEXT: Day 5 adds the sound facts and asks this same query.
; HOOK: !(match &self (sound dog $s) $s)
!(match &self (sound dog $s) $s)
; ANSWER: No results.
; WHY: No (sound dog ...) fact exists in this space yet.