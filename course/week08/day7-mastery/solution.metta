(= (check $a $b) (if (== $a $b) pass (mismatch $a $b)))
(= (double $x) (* 2 $x))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))

!(check (double 6) 12)
!(check (fib 7) 13)
!(check (get-metatype mango) Symbol)
!(check (qml-bell-00 "bell") 0.5)
!(superpose (a b))
