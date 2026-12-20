(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(= (double $x) (* 2 $x))
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))

!(check (double 5) 10)
!(check (fac 4) 24)
!(check 1 2)
!(check (size-atom (a b)) 2)
