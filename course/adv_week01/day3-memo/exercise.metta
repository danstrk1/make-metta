; Day 3.
!(import! &self (library lib_memo))
(= (double $x) (+ $x $x))
!(memoize double)

; 1) ask double of 5

