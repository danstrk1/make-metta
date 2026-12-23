; Break | Concept and vocabulary: expressions and ! evaluation.
; PREDICT: Does this nested expression run without !?
; Run: python3 tools/check.py week01 --examples --day 2
; NEXT: Day 3 asks the same expression, then matches a fact.
; HOOK: (* 4 (+ 1 2))
(* 4 (+ 1 2))
; ANSWER: No results.
; WHY: An expression without ! is data, even when its parts look computable.