; Observe | Concept and vocabulary: match retrieves a newly added fact.
; PREDICT: What kind of pet is Nala?
; Run: python3 tools/check.py week01 --examples --day 7
; NEXT: Week 2 asks how match can return many answers.
; RESOLVES: !(match &self (pet nala $kind) $kind)
(pet nala cat)
!(match &self (pet nala $kind) $kind)
; ANSWER: cat
; WHY: The mastery facts now include (pet nala cat).