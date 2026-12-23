; Break | Concept and vocabulary: match and the current space.
; PREDICT: What will match return when no ocean color fact exists?
; Run: python3 tools/check.py week01 --examples --day 3
; NEXT: Day 4 adds a fact for ocean and makes this query answer.
; HOOK: !(match &self (color ocean $c) $c)
!(match &self (color ocean $c) $c)
; ANSWER: No results.
; WHY: match searches only facts that fit the requested shape.