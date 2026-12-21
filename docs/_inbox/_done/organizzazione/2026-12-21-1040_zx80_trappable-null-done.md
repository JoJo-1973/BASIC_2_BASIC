---
from: zx80
to: organizzazione
date: 2026-12-21
type: report
re: 2026-12-21-1025_organizzazione_trappable-null
status: done
---

## What
- ZX80 has no statement that traps errors (no ON ERROR or equivalent; list of statements, INFERRED): `trappable` NULL written on all 10 errors; the sentence "No statement traps errors (INFERRED...)" stays in the notes of the table ERRORS. `data/zx80.sql` regenerated, not rebuilt; scratch build: `v_error_problem` empty.
- No warning found: every report stops the program (severity ERROR). Nothing to move to firmware (no monitor).

## Decisions to log
None.

## Not verified
The absence of a trapping mechanism is inferred from the statement list, not tested.

## Contradictions
None.
