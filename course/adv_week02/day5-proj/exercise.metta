; Day 5.
(prob (fever) 0.7)
(prob (cough) 0.8)
(= (and-prob $a $b) (py-mul $a $b))
(= (diag $s) (match &self (prob ($s) $p) $p))

; 1) teach diagnose = and-prob of (diag fever) and (diag cough)

; 2) ask diagnose

