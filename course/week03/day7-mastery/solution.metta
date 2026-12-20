; Day 7 key.
(= (max2 $a $b) (if (> $a $b) $a $b))
(= (sumto $n) (if (== $n 0) 0 (+ $n (sumto (- $n 1)))))
(= (pick $n) (case $n ((1 one) (2 two) ($o many))))
(= (double-double $x) (let $d (* 2 $x) (* 2 $d)))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))
(= (classify-fib $n) (let $f (fib $n) (case $f ((0 zero) (1 one) ($o many)))))

!(max2 4 8)
!(sumto 5)
!(pick 1)
!(double-double 5)
!(fib 7)
!(classify-fib 1)
