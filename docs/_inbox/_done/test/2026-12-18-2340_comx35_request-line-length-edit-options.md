---
from: comx35
to: test
date: 2026-12-18
type: request
re: -
status: done
---

## What
Two test blocks for COMX35_BASIC_V100 (box, V1.00), INFERRED results as usual:
1. Maximum length of a program line: type a line `10 REM` followed by more and more characters (by steps of 10, then of 1 near the limit) and record the length at which ERR CODE 39 (Line buffer OVERFLOW) appears, and what the screen shows beyond it. Repeat with a line of keywords only (`10 PRINT:PRINT:...`) and with a line with a long string `10 PRINT "AAAA..."`, to see whether the limit counts characters or tokens. Say whether the line number is counted. Repeat the characters-only case with the Superboard ROM if the Emma 02 can run it.
2. The EDIT options: `EDIT 10` on `10 PRINT "HELLO"`: move the cursor with SPACE, option `I` (insert SAY), `D` (delete with SPACE), `C` (change), [[CNTL + S]] to put the line back, a second [[CNTL + S]] to leave, and [[CNTL + C]] to abort; LIST after each to see the line. Record also what happens with CR instead of CNTL-S, and what the cursor keys and the Delete key do inside the edit mode.

## Files (md5)
None.

## Decisions to log
None.

## Not verified
All; the manual text is in the intro manual ver 2, pp. 55-57 (section 3.11).

## Contradictions
None.
