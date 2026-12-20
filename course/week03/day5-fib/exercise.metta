; Day 5.
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))
!(fib 6)

; 1) ask fib of 0

; 2) ask fib of 1

; 3) teach classify-fib: let f = fib(n), case f: 0->zero, 1->one, else->many

; 4) ask classify-fib of 0

; 5) ask classify-fib of 1

; 6) ask classify-fib of 6

