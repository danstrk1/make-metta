; Perturb | Concept and vocabulary: match and a variable hole in the first position.
; PREDICT: Which thing has the color red?
; Run: python3 tools/check.py week01 --examples --day 3
; NEXT: example3.metta asks for a fact that is not in the space.
(color blood red)
!(match &self (color $thing red) $thing)
; ANSWER: blood
; WHY: The fixed color is red; $thing captures the first position.