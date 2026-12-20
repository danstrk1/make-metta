; Day 3 key.
!(import! &self (library lib_memo))
(= (double $x) (+ $x $x))
!(memoize double)
!(double 5)
