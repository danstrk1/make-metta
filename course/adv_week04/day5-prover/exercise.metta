; Day 5.
(Rule (=> (A $x) (B $x)))
(Rule (=> (B $x) (C $x)))
; 1) ask ure &self (A Cat) -> should chain to C? No, just one step.
; Wait, let's just query the rules directly for the proof.
; 1) ask ure &self (B Cat) -> (C Cat)
; 2) ask ure &self (A Dog) -> (B Dog)
