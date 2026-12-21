; Day 3 key.
(= (and-prob $a $b) (py-mul $a $b))
(= (or-prob $a $b) (py-add $a (py-sub $b (and-prob $a $b))))
!(or-prob 0.6 0.8)
