; Day 6. Rules given; write the queries.
(= (abs $x) (if (< $x 0) (- 0 $x) $x))
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))
(= (grade $s) (case $s ((a excellent) (b good) ($other keep-going))))
(= (square-plus $x) (let $s (* $x $x) (+ $s 1)))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))

; 1) abs of -9

; 2) fac of 4

; 3) grade of b

; 4) square-plus of 5

; 5) fib of 5

