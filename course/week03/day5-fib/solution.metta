; Day 5 key.
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))
(= (classify-fib $n) (let $f (fib $n) (case $f ((0 zero) (1 one) ($o many)))))

!(fib 6)
!(fib 0)
!(fib 1)
!(classify-fib 0)
!(classify-fib 1)
!(classify-fib 6)
