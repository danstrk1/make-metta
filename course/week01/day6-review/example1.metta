; Observe | Concept and vocabulary: add a fact, then retrieve it with match.
; PREDICT: Which sound will the new fact make available?
; Run: python3 tools/check.py week01 --examples --day 6
; NEXT: example2.metta revisits color facts from Day 3.
; RESOLVES: !(match &self (sound fish $s) $s)
(sound fish splash)
!(match &self (sound fish $s) $s)
; ANSWER: splash
; WHY: The query now matches (sound fish splash).