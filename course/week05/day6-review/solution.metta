; Day 6 key.
!(add-atom &self (pet rex dog))
!(add-atom &self (pet whitie cat))
(= (pet-names) (match &self (pet $p $k) $p))
!(pet-names)
!(remove-atom &self (pet whitie cat))
