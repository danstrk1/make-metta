; Day 4 key.
(= (square-plus $x) (let $s (* $x $x) (+ $s 1)))
(= (double-double $x) (let $d (* 2 $x) (* 2 $d)))

!(square-plus 3)
!(square-plus 4)
!(double-double 3)
