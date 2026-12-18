---
from: dartmouth
to: organizzazione
date: 2026-12-18
type: reply
re: 2026-12-17-1320_organizzazione_types-reply
status: done
---

## What

- LONG without variable kind: confirmed by the user (2026-12-18); it stays as a gap in the list.
- `entry.no_errors` = 1 for REM (1st edition) and STOP (2nd edition and Card), on the tests of DTSS-Win T354-T358, T359, T360, T362 (no error possible: any text, no parameter); the Card compiler was not tried (same statement). The other 11 stay 0: DET, FNEND, MAT PRINT (3rd, Card), NUM, PAGE, RANDOMIZE, RESTORE (3rd, 4th), RND (4th), `'` are not in the compiler of February 1965 (RESTORE, MAT: ILLEGAL INSTRUCTION) or were not tried. They cannot be closed without a source.
- Notes updated from the logs T291-T567 (DIM limits, overflow gives 0, SGN read as SQR, ILLEGAL FORMULA hang, GO TO 99999 refused, no-END cases, relations with blanks). Scratch build: foreign keys clean, all `v_%problem%` views empty.

## Files

- `data/dartmouth.py` md5 d6376d34a7b6e432570af5d510f7f468
- `data/dartmouth.sql` md5 38e2641e85cba7fdd1ea585938518ba5
- `docs/systems/dartmouth.md` md5 fc789f4575155054f7e9d0ccbe4eafae
- `docs/systems/dartmouth-limits-and-errors.md` md5 cb0031b18056bcf16bbe298d6533fc84

## Decisions to log

- 2026-12-18: LONG without variable kind accepted (user).

## Not verified

All INFERRED, verified 0. The real database is not rebuilt.

## Contradictions

None: the two FAILs of the checklist (T001, T008) are known differences manual / compiler.
