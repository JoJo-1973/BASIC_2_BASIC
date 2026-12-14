---
from: altair
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1330_organizzazione_site-violations.md
status: done
---

## What

A11 for Altair: `no_errors` = 1 on END, STOP, RESTORE, REM, DATA (1.0) and END, STOP, REM, DATA (2.0), read in the code (INFERRED, `verified` = 0; `v_entry_no_errors_problem` empty on a scratch build). Errors recorded for 2.0 POKE, PEEK, OUT, INP, WAIT, CHR$ (FC) and LEN, VAL, STR$ (TM). Still without errors and without `no_errors` (gap on purpose, the shared argument conversion does not give one reading each): PRINT, SGN, INT, ABS, RND, FRE, POS, NEW, LIST/CLEAR of 2.0, the unary minus/plus and the relational signs. A21 of the four forms: acknowledged, nothing to do.

Scratch build of the database OK. A rebuild is needed.

## Files

- `data/altair.py` md5 47e578897b9285ef9000b2efb9717997
- `docs/systems/altair.md`

## Decisions to log

None.

## Not verified

All new rows are unverified (`verified` = 0, evidence INFERRED); the errors of 2.0 come from reading the code, not a run.

## Contradictions

None.
