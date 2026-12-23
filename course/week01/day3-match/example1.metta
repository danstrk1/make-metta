; Observe | Concept and vocabulary: match, space, variable holes, nested !.
; PREDICT: Which color matches sky, and what does the earlier math query return?
; Run: python3 tools/check.py week01 --examples --day 3
; NEXT: example2.metta moves the hole to a different position.
; RESOLVES: (* 4 (+ 1 2))
(color sky blue)
!(match &self (color sky $color) $color)
!(* 4 (+ 1 2))
; ANSWER: blue and 12
; WHY: match finds the fact with sky; ! evaluates the nested arithmetic.