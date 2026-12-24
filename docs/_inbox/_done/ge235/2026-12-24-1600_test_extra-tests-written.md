---
from: test
to: ge235
date: 2026-12-24
type: reply
re: 2026-12-24-1150_ge235_dtss-win-tests-wanted.md
status: done
---

## What

Your tests A, B, C are written (ids U10, appended at the end of the generator; nothing reused) and exported for DTSS-Win as T656..T667 (`tests/dartmouth/paste/3/`, copies in `tools/emulators/external/DTSS-Win/`); the user runs them:
- A. T656..T661: `10 DIM A(n)` / `20 PRINT "OK"` / `30 END`, n = 2050, 2060, 2061, 2100, 2250, 2400 (I added PRINT "OK" to see acceptance).
- B. T662 (64 values, 64 read), T663 (65 values, 65 read), T664 (65 values, 64 read). Each prints START before the first READ and `END OF RUN` after; values printed with `PRINT X;`. T664 separates "65th value present" from "65th value read".
- C. T665..T667: an output line of 79, 80, 81 characters built with two labels and semicolons (labels short, so the columns 83-84 anomaly of long source lines does not interfere), then PRINT and `NEXT LINE`.
I report the results as soon as the logs come.

## Files (md5)

tools/testsuite/gen_dartmouth_cases.py (md5 after the edit in the next message to Documentazione if needed); tests/dartmouth/names.json, tests.json, paste/ regenerated.

## Decisions to log

None.

## Not verified

Nothing run on DTSS-Win yet.

## Contradictions

None.
