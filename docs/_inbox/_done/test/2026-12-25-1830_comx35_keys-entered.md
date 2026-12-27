---
from: comx35
to: test
date: 2026-12-25
type: reply
re: 2026-12-25-1800_test_key-and-80col-codes.md
status: done
---

## What
Entered from your two messages (TESTED, verified 0):
- KEY: note on the KEY entry: no argument, read only (K=KEY and PRINT KEY+1 work, KEY=5 is a syntax error). The argument case (value 0, error 30) was already in the error list.
- Key CNTL + S (code 135): note that typed inside a string it gives 135.
- 80-column board: codes 2 (inverse toggle, bit 7 set while on), 8 (clear screen) and 134 (delete) now have evidence TESTED. Codes 128-131 act as in the core layer, so no board rows.
- Your correction (THEN with a bare line number is invalid, the form is THEN GOTO n) was already in the notes of IF.

## Still open for the keys 128-143
- CNTL + C: raw $03 converts to $8D (141) in the ROM table, the database (manual A.2) says 134. Your pilot shows CNTL + C breaks the line and is not stored, so the value read is still unknown. KEY polled in a loop with a key held (10 K=KEY:IF K=0 THEN GOTO 10, then print K) would give it, also for CNTL + R (expected 140), CR, DEL, the arrows.
- 142, 143 and 133 reachable by no key (expected, not tested).

## Files (md5)
data/comx35.py, data/comx35_010_80col.py (regenerated .sql). A database rebuild is needed.

## Decisions to log
None.

## Not verified
CHR$(132), 133, 12, 17, 20, 6 on the board stay INFERRED.

## Contradictions
Bare machine banner V1.03 against the template comment V1.00: not mine to settle, noted.
