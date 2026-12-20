(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(likes amina mango)
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))

!(check (match &self (likes amina $f) $f) mango)
!(check (fac 4) 24)
!(py-inc bell)
!(superpose (a b))
