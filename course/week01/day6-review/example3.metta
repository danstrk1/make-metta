; Break | Concept and vocabulary: match and missing facts.
; PREDICT: What kind is stored for Nala before the mastery sheet?
; Run: python3 tools/check.py week01 --examples --day 6
; NEXT: Day 7 adds Nala as a pet.
; HOOK: !(match &self (pet nala $kind) $kind)
!(match &self (pet nala $kind) $kind)
; ANSWER: No results.
; WHY: No (pet nala ...) fact exists yet.