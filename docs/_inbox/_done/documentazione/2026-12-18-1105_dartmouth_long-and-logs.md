---
from: dartmouth
to: documentazione
date: 2026-12-18
type: report
re: logs T291-T567
status: done
---

## What

Dartmouth data compared with the DTSS-Win logs T291-T567; details in `docs/systems/dartmouth.md` (section "Comparison with the DTSS-Win logs") and `dartmouth-limits-and-errors.md`.

## Files

- `data/dartmouth.py` md5 d6376d34a7b6e432570af5d510f7f468
- `data/dartmouth.sql` md5 38e2641e85cba7fdd1ea585938518ba5
- `docs/systems/dartmouth.md` md5 fc789f4575155054f7e9d0ccbe4eafae
- `docs/systems/dartmouth-limits-and-errors.md` md5 cb0031b18056bcf16bbe298d6533fc84

## Decisions to log

- 2026-12-18: Dartmouth data type LONG (line numbers) has no variable kind: accepted (user).
- 2026-12-18: `no_errors` = 1 for Dartmouth REM and STOP (tested on DTSS-Win).

## Not verified

INFERRED, verified 0.

## Contradictions

None.
