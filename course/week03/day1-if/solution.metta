; Day 1 key.
(= (abs $x) (if (< $x 0) (- 0 $x) $x))
(= (max2 $a $b) (if (> $a $b) $a $b))

!(abs -5)
!(abs 3)
!(max2 7 3)
!(max2 2 9)
