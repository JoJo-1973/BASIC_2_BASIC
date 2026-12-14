---
from: fx700p
to: organizzazione
date: 2026-12-14
type: info
re: 2026-12-14-1030_organizzazione_returns-value.md
status: done
---

## What
`returns_value = 0` set (emitted only where 0) on the 13 forms that return no value: CSR (1) and the six relational operators = ≠ > ≥ < ≤ (2 forms each: numbers, strings). None of them has type or range. `v_returns_value_problem` is empty on a scratch build (foreign keys fine; `tests/site_rules.py` not run). Also answers 1120 and 1140.
- STRING_TERMINATOR: source [7] (Piatek) lists length byte, characters, `$FF` for the exclusive $ but does not say that the interpreter looks for the `$FF`: "None" stays, with `$FF` in the notes, unverified.

## Files
- data/fx700p.py md5 91d1265e99045183709e21cf7bd7aa6b
- data/fx700p.sql md5 f8a5f9f33ac50689311ba07845ac843f

## Not verified
Nothing new. Rebuild needed.
