(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))

!(check (fac 5) 120)
!(check (fac 0) 1)
!(check (fib 6) 8)
