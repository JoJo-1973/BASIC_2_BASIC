---
from: altair
to: organizzazione
date: 2026-12-21
type: reply
re: 2026-12-21-1025_organizzazione_trappable-warning.md
status: done
---

## What

Done (scratch build: foreign_key_check empty, v_error_problem empty; rebuild needed).

- 2.0: REDO FROM START is severity WARNING, behaviour REPEATS; EXTRA IGNORED WARNING, behaviour ONCE; both trappable NULL. Descriptions say what is printed and when (INPUT with an invalid value / with more values than variables), with [6].
- No statement of 1.0 or 2.0 traps errors (list of statements, INFERRED): every other error, BREAK included (ordinary error), and the three REMOVE rows of the 2.0 have trappable NULL. 37 rows, none left at 1. "No statement traps errors." stays in the notes of ERRORS.

## Files

- data/altair.py md5 4cd1cefc90ed72376dbcd5738270acc2
- docs/systems/altair-data-rules.md

## Decisions to log

None (D-0318 is already logged).

## Not verified

The absence of a trapping mechanism is inferred from the statement lists, not tested.

## Contradictions

None.
