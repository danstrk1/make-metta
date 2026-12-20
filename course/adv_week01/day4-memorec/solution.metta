; Day 4 key.
!(import! &self (library lib_memo))
(= (fib $n) (if (< $n 2) $n (+ (fib (- $n 1)) (fib (- $n 2)))))
!(memoize fib)
!(fib 10)
