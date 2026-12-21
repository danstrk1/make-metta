; Day 5 key.
(prob (fever) 0.7)
(prob (cough) 0.8)
(= (and-prob $a $b) (py-mul $a $b))
(= (diag $s) (match &self (prob ($s) $p) $p))
(= (diagnose) (and-prob (diag fever) (diag cough)))
!(diagnose)
