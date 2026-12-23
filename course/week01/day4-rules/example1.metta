; Observe | Concept and vocabulary: = defines a rule; match reads facts.
; PREDICT: What color and number will the two questions return?
; Run: python3 tools/check.py week01 --examples --day 4
; NEXT: example2.metta gives a rule two inputs.
; RESOLVES: !(match &self (color ocean $c) $c)
(color ocean blue)
(= (double $x) (* 2 $x))
!(match &self (color ocean $c) $c)
!(double 21)
; ANSWER: blue and 42
; WHY: The new fact resolves the empty match; double multiplies by two.