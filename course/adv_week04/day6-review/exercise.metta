; Day 6.
(Rule (=> (A $x) (B $x)))
(Rule (=> (B $x) (C $x)))
; 1) ask ure-chain &self (A A) (C A)
; 2) ask ure-chain &self (A B) (C B) -- wait, input is A.
; Let's just do:
; 1) ask ure &self (A A)
; 2) ask ure-chain &self (A A) (C A)
