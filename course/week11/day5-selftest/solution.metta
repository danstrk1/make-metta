(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(likes amina mango)
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))
(: mango Fruit)

!(check (match &self (likes amina $f) $f) mango)
!(check (fac 5) 120)
!(check (get-type mango) Fruit)
!(check (py-inc 41) 42)
