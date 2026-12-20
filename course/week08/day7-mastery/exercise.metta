; Day 7.
(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(= (double $x) (* 2 $x))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))

; 1) check double 6 = 12

; 2) check fib 7 = 13

; 3) check get-metatype of mango = Symbol

; 4) check qml-bell-00 of "bell" = 0.5

; 5) superpose the list (a b)

