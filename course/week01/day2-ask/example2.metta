; Perturb | Concept and vocabulary: !, nested arithmetic, *.
; PREDICT: Evaluate the inner sum first. What is the final product?
; Run: python3 tools/check.py week01 --examples --day 2
; NEXT: example3.metta removes ! from the nested expression.
!(* 4 (+ 1 2))
; ANSWER: 12
; WHY: (+ 1 2) is 3, then (* 4 3) is 12.