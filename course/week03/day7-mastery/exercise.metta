; Day 7. Rules given; write the six queries.
(= (max2 $a $b) (if (> $a $b) $a $b))
(= (sumto $n) (if (== $n 0) 0 (+ $n (sumto (- $n 1)))))
(= (pick $n) (case $n ((1 one) (2 two) ($o many))))
(= (double-double $x) (let $d (* 2 $x) (* 2 $d)))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))
(= (classify-fib $n) (let $f (fib $n) (case $f ((0 zero) (1 one) ($o many)))))

; 1) max2 of 4 and 8

; 2) sumto of 5

; 3) pick of 1

; 4) double-double of 5

; 5) fib of 7

; 6) classify-fib of 1

