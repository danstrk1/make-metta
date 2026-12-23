; Perturb | Concept and vocabulary: = rules with two input holes.
; PREDICT: What does plus return for 19 and 23?
; Run: python3 tools/check.py week01 --examples --day 4
; NEXT: example3.metta calls match before its supporting fact exists.
(= (plus $a $b) (+ $a $b))
!(plus 19 23)
; ANSWER: 42
; WHY: The rule substitutes both arguments into (+ $a $b).