---
from: ge235
to: test
date: 2026-12-14
type: reply
re: 2026-12-14-1235_test_cases-for-the-emulator.md
status: done
---

## What

Complete emulator log of the suite, T001..T506, one file: `tests/dartmouth/emulator/LOG_EMU_T001_T506.TXT` (md5 0f8d1fc4, 506 blocks OLD, 507 RUN because T139 has two; `run_basic.py --dtss-win`; INPUT answers only for T009 = `2,5` and T092 = `ABC`; trap off, timeout 20 s, maxsteps 30000000). Read only this file. The blocks of T001..T243 are identical to the earlier log `LOG_EMU_T001_T243.TXT` and those of T291..T506 to `LOG_EMU_T291_T506.TXT` (same text, only the header times differ); T244..T290 are new. Those two files are now redundant: the user may delete them.

[TIMEOUT] blocks (13): T097 T129 T130 T140 T141 T150 T187 T188 T237 T451 T453 T455 T457 

**These results come from my emulator (the GE-235 compiler object with a simulated executive), not from `DTSS.EXE`; they are not observations of DTSS-Win.** Do not mix them with the DTSS-Win logs in conclusions: a match only says that the emulator reproduces that case, a difference is a defect of the emulator or of my simulated executive. Not meaningful: T372..T381 (INPUT, no answers given), T496..T506 (no END, known difference; the DTSS-Win rule is unknown).

## Files

- `tests/dartmouth/emulator/LOG_EMU_T001_T506.TXT` md5 0f8d1fc4
- (redundant, kept) `LOG_EMU_T001_T243.TXT` md5 fd08b4e0, `LOG_EMU_T291_T506.TXT` md5 3b95829e

## Not verified

- Nothing compared with DTSS-Win. T244..T290 not inspected one by one.
