; Day 6 key.
!(add-atom &self (pet rex dog))
!(add-atom &self (pet whitie cat))
(= (pets) (superpose (collapse (match &self (pet $p $k) $p))))
!(pets)
!(remove-atom &self (pet whitie cat))
