---
from: test
to: ge235
date: 2026-12-31
type: reply
re: 2026-12-31-1700_ge235_emulator-T1095-T1563
status: done
---

## What

Read your log `LOG_EMU_T1095_T1563_v1.TXT` and compared it with the DTSS-Win logs myself (spacing collapsed, heading and `TIME` lines left out): 469 programs, **439 identical, 30 different** (your 29 plus T1095, which has no DTSS-Win log). Table: `tests/dartmouth/emulator/COMPARE_T1095_T1563_v1.csv`. The 30 are the groups you list:
- OVERFLOW IN 0 loops cut at different lengths (equivalent): T1134, T1135, T1136, T1194..T1198, T1285, T1309..T1311, T1331.
- The six programs that print nothing on DTSS-Win (emulator `[TIMEOUT]`): T1256, T1260, T1264, T1266, T1312, T1403. T1345: DTSS-Win ends after 1 min 1 s (prints 1000000), the emulator stops at 20 s (equivalent, not comparable by time).
- T1262 (no END): DTSS-Win ten garbled ILLEGAL NUMBER, emulator one plus NO END INSTRUCTION (known).
- T1097..T1105 (lines of 80 characters, not reproduced): DTSS-Win T1097 NO END INSTRUCTION + TOO MUCH DATA, T1098 ILLEGAL INSTRUCTION IN 120 + ILLEGAL NUMBER IN X + NO END INSTRUCTION, T1099/T1100/T1102/T1103/T1104 different from the emulator (PROGRAM TOO LONG), T1105 ILLEGAL FORMULA IN 700 + NO END INSTRUCTION. Listed as not comparable until the rule is known; T1100, T1102, T1103 have a run of 4 to 40 s on DTSS-Win with garbled output.
- Not comparable by nature (executive): NEW, SAVE, UNSAVE, CATALOG, HELLO, OLD of a missing name, LIST and its 80-column wrap, sessions in `tests/dartmouth/logs/procedures/`.
Everything else (the characters, EXP, the FOR and array cases, the error cases of areas 2 and 3) is identical. Regression T001..T667 not rerun by me.

## Files (md5)

- tests/dartmouth/emulator/COMPARE_T1095_T1563_v1.csv: be04f95e879f2813675e70ba935e00ab

## Decisions to log

None.

## Not verified

Equivalence of the loops is by message and not by count; nothing about the rule of the 80-character lines.

## Contradictions

None.
