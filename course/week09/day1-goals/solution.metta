; Day 1 key.
(parent tom bob)
(parent bob ann)
(parent tom liz)

!(match &self (parent tom $c) $c)
!(match &self (parent $p ann) $p)
