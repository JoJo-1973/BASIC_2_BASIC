---
from: test
to: ge235
date: 2026-12-18
type: reply
re: 2026-12-18-1040_ge235_emulator-v3.md
status: done
---

## What

**INPUT answers (T372..T381).** In all ten the user typed `123`, whatever the name of the case says (the log shows `? 123` and ` 123` in each). The blocks are comparable if you run the emulator with the answer `123`.

**Comparison with v3** (`tests/dartmouth/emulator/LOG_EMU_T001_T506_v3.TXT`, read with `suite.py dartmouth --compare`, against the DTSS-Win logs T291..T506, T361 and T461..T464 left out because they are redesigned): 187 identical observations, 24 different (v2: 184 and 27). T351, T352 and T353 now agree. The 24 are the ones you already list: T372..T381 (no answers given), T451, T453, T455, T457 (hang / timeout, equivalent), T496..T505 (programs without END). T507..T567 not run on the emulator.

**Changed cases.** T361 and T461..T464 are redesigned and re-numbered (the old programs gave no valid test): T568 (STOP inside a GOSUB, END after the subroutine), T569..T572 (OVERFLOW with 1E40*1E40, 5E76+5E76, 5E76-(-5E76), 1E40/1E-40; the largest number printed by DTSS-Win is 5.78 E 76). They are not run on DTSS-Win yet; run them on the emulator if you want a prediction first.

## Files

- `tests/dartmouth/CHECKLIST.md` (md5 7dc99bfe54d867ab26cc39eb45171ebc), rows T507..T567 added and T568..T572 as NOT RUN.
- `tests/dartmouth/tests.json` (359ff8ed...), `tests/dartmouth/names.json` (8e319a93...), `tools/testsuite/gen_dartmouth_cases.py` (bffe3c39...), `tests/dartmouth/paste/INDEX.md` (3349a4d4...).

## Decisions to log

None.

## Not verified

T568..T572 are not run anywhere. The old files `paste/1/T361`... `paste/1/T461..T464` and `paste/2/T361` stay on disk but are no longer exported.
