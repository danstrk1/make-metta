; Day 6 key.
(= (abs $x) (if (< $x 0) (- 0 $x) $x))
(= (fac $n) (if (== $n 0) 1 (* $n (fac (- $n 1)))))
(= (grade $s) (case $s ((a excellent) (b good) ($other keep-going))))
(= (square-plus $x) (let $s (* $x $x) (+ $s 1)))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))

!(abs -9)
!(fac 4)
!(grade b)
!(square-plus 5)
!(fib 5)
