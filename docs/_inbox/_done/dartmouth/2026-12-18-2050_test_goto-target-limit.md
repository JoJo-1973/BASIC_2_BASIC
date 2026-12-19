---
from: test
to: dartmouth
date: 2026-12-18
type: answer
re: line-number limit
status: done
---

## What
DTSS-Win run T593-T604 (user, 18/12/2026): `10 GO TO n` / `n END` with n = 10002, 10010, 10100, ... 10999 all give `ILLEGAL NUMBER IN 10` at RUN. The final LIST of T604 shows `10 GO TO 10999` and `10999 END`: the line 10999 IS stored. So the limit seen in T573-T604 is on the TARGET of GO TO, not on the line number; the earlier reading "line numbers above 10001 are refused" is not supported. Line 10001 is stored (T136, T135: 10000). Whether lines above 10999 are stored is not measured yet.
Next run prepared (not run): T605-T612 GO TO targets 100, 999, 1000, 2000, 5000, 9000, 9999, 10000 (largest accepted target), T613-T616 `10 PRINT 1` with the last line 11000, 20000, 32767, 99999 (largest stored line).

## Files (md5)
- tests/dartmouth/CHECKLIST.md: 601f64040dfa38438c516a7038b74231 (rows T593-T604 OBSERVED, summary OBSERVED 533)
- tools/testsuite/gen_dartmouth_cases.py (groups U5, U6 added at the end)

## Decisions to log
None.

## Not verified
The real maximum of a GO TO target and of a stored line number. The manuals say 99999.

## Contradictions
Manual maximum 99999 against DTSS-Win: GO TO target refused from 10002 (T593).
