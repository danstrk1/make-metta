; Day 7 key.
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))
!(py-len "test")
!(fib 6)
