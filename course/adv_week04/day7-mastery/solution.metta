
; Metaprogramming: Rules as Data
; We store rules as facts: (Rule (=> (Query) (Answer)))
(= (ure-apply $rule $input)
   (match &self (Rule (=> $input $output)) $output))

; The URE Pattern: Search the space for a rule that matches the query
(= (ure $kb $query)
   (match $kb (Rule (=> $query $ans)) $ans))

; Recursive URE: Chain two rules
(= (ure-chain $kb $start $end)
   (let $mid (match $kb (Rule (=> $start $mid)) $mid)
        (match $kb (Rule (=> $mid $end)) $end)))

(Rule (=> (X $x) (Y $x)))
(Rule (=> (Y $x) (Z $x)))
(Rule (=> (A $x) (B $x)))
!(ure-chain &self (X X) (Z X))
!(ure &self (A Y))
