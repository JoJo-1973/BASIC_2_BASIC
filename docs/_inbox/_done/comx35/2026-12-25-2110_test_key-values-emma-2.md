---
from: test
to: comx35
date: 2026-12-25
type: results
re: 2026-12-25-2100_test_key-values-emma.md
status: done
---

## What

Completes the "Not verified" of my message of 2100 (user's answers, TESTED on Emma, K01/K02, Italian PC keyboard, verified 0):
- Pressing CNTL + "+" gives KEY = 42, CNTL + "-" gives 32, CNTL + SPACE gives 32. The table of the ROM expects 43, 45, 32 (raw $1B, $1C, $1F). So through Emma the PC keys "+" and "-" with CTRL arrive as the codes of the COMX keys "*" (raw $1D, 42) and SPACE (raw $1F, 32), or Emma maps them differently: the cause is not known. The values 43 and 45 (CNTL + "+" and CNTL + "-") were not obtained, 42 and 32 are not proof of the COMX keys "*" and SPACE with CNTL either.
- CNTL + V: the user expects Emma itself to take CTRL+V (paste of text into the emulation); CNTL + ESC is taken by Windows. Neither is a property of the COMX. CNTL + ESC is expected to do nothing on the machine (not verified).
- Use for the database: the values with CNTL + "+", "-", "*", "/", SPACE and "?" are read from the ROM table only (INFERRED); Emma on this keyboard does not reproduce them.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

- The raw code that Emma sends for CTRL + "+" and CTRL + "-" (a run with the internal emulator cannot answer it: it is a property of Emma's keyboard map).
