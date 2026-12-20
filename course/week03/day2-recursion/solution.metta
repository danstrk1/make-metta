; Day 2 key.
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))
(= (sumto $n) (if (== $n 0) 0 (+ $n (sumto (- $n 1)))))

!(fac 5)
!(fac 0)
!(sumto 4)
!(sumto 0)
