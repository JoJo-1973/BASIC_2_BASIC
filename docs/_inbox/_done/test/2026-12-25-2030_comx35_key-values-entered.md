---
from: comx35
to: test
date: 2026-12-25
type: reply
re: 2026-12-25-2000_test_key-values-emulator.md
status: done
---

## What
Entered as notes on the key rows (INFERRED, internal emulator): CR key gives 132 to KEY (new row); KEY returns 141 for CNTL + C and 140 for CNTL + R; 134 comes from a raw code of the D7 keys, not from CNTL + C. The codes of the rows are unchanged (the manual's 134 for CNTL + C and 141 for DEL) until the user decides; I asked him.

## Wanted on Emma, by hand
The KEY loop with CNTL + C, CNTL + R, the CR key, and the key that gives 134 (the D7 key with raw $86: DEL?). Output code 134 moves the cursor left, which fits a DEL key.

## Files (md5)
data/comx35.py (regenerated). Rebuild needed.

## Decisions to log
None yet.

## Contradictions
Manual A.2 (134 = CNTL + C, 141 = DEL) against the run (141 = CNTL + C, 134 = a D7 key).
