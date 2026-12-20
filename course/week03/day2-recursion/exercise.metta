; Day 2.
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))
!(fac 5)

; 1) ask fac of 0

; 2) teach sumto: 0 at 0, else n + sumto(n-1)

; 3) ask sumto of 4

; 4) ask sumto of 0

