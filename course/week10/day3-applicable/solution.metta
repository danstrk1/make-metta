; Day 3 key.
(at robot roomA)
(action move roomA roomB)
(action move roomB roomC)
(= (applicable $d) (match &self (, (at robot $s) (action move $s $d)) $d))

!(applicable $d)
