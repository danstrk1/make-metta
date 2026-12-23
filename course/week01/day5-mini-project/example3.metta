; Break | Concept and vocabulary: match returns no result when a fact is absent.
; PREDICT: What sound is stored for fish in this space?
; Run: python3 tools/check.py week01 --examples --day 5
; NEXT: Day 6 adds a fish sound and reruns this query.
; HOOK: !(match &self (sound fish $s) $s)
!(match &self (sound fish $s) $s)
; ANSWER: No results.
; WHY: There is no (sound fish ...) fact to match.