; Perturb | Concept and vocabulary: match retrieves a value from a fact.
; PREDICT: Which color is paired with sunset?
; Run: python3 tools/check.py week01 --examples --day 6
; NEXT: example3.metta asks for a pet that has not been introduced.
(color sunset orange)
!(match &self (color sunset $color) $color)
; ANSWER: orange
; WHY: The $color hole captures the final position in the fact.