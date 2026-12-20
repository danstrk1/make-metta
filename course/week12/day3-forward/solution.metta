(gate cx q0 q1)
(= (forward-entangled) (match &self (gate cx $a $b) (add-atom &self (entangled $a $b))))

!(forward-entangled)
