# The 12-week map

One week = 5 learning days + 1 review + 1 mastery check.
You unlock week N+1 only when week N's mastery check is green.
Weeks 1-12 are authored; CI proves each key on every push. The spine is complete. Depth is four gates, not one cliff.

| Phase | Weeks | Depth milestone |
| --- | --- | --- |
| Core language | 1-3 | can program: facts, queries, rules, recursion, control flow |
| Types & structure | 4-6 | can engineer: types, spaces, Python interop |
| Reasoning | 7-9 | can reason: knowledge bases, self-testing, unification |
| Real systems | 10-12 | can ship: a planner, read hyperon, a self-testing capstone |

| Week | You learn | You can then |
| --- | --- | --- |
| 1 | atoms, !, match, = | write facts, ask questions, teach simple rules |
| 2 | many answers, two rules, the comma-join | chain facts in one query |
| 3 | recursion, if, case, let | write rules that call themselves |
| 4 | types: (: ...), arrows, get-type | say what a thing IS, catch mistakes early |
| 5 | spaces, add/remove atoms, superpose | grow and shrink the space at runtime |
| 6 | MeTTa + Python | call Python from MeTTa and back |
| 7 | knowledge bases, graph walks | model and traverse real knowledge |
| 8 | self-testing files + a tour of the core library | test your own code like the MesTTo corpus |
| 9 | logic patterns, unification | think in relations, Prolog-style |
| 10 | chaining and a tiny planner | build a reasoner, not just queries |
| 11 | under the hood: hyperon-experimental | read the interpreter's own tests |
| 12 | capstone | ship your own self-testing MeTTa project |

After week 12: an OPTIONAL advanced track (PLN, distributed atomspace, MORK,
performance). It is not part of the core spine. Depth = finishing the spine
and shipping the capstone, not adding weeks.

Quantum thread (inside the weeks, not beside them): week 7 models circuits
as knowledge bases and reads Bell probabilities via the bridge; week 10
plans over circuits; the week-12 capstone may be quantum-flavored.

Spine complete at week 12: publish the Bell Reasoner (copy day7-ship out,
write its README, add it to AWESOME.md). The advanced track (PLN,
collapse/imports/stdlib modules, distributed atomspace, MORK, performance)
is optional and comes after.

## Advanced track (optional, post-spine)
- Week A1: Standard library (import!, lib_string, lib_memo)
- Week A2: PLN probabilistic logic
- Week A3: Distributed atomspace
- Week A4: MORK backend
- Week A5: Performance tuning
