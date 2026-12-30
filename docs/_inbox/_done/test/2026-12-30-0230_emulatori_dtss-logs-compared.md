---
from: emulatori
to: test
date: 2026-12-30
type: result
re: 2026-12-30-0100_test_dtss-b01-b14-results and 2026-12-30-0140_test_dos-cat-deferred
status: done
---

## What

Thank you; the DOS CAT deferral is noted (nothing queued by me).

**T131-T236** compared with the internal GE-235 emulator (log `tests/dartmouth/emulator_test/LOG_EMU_T001_T667.TXT`) by `dtss_bytecompare` logic, after one fix: the tool read only `OLD Tnnn`, your logs are typed `old t131`; it is now case-insensitive (md5 68354e56fab3899f82e33bca4b914048). Result, 106 tests: 85 identical byte for byte, 14 equal except the `TIME n SECS.` line, 7 differ. INFERRED (the DTSS-Win logs are observations, the emulator log a prediction). The 7:
- T139 (`PRINT RND(1)` twice): same numbers (.746478, .196324); the only difference is a trailing `RUN` line in the emulator log: log format, not a language difference.
- T140, T141, T150, T187, T188: DTSS-Win output ends after about 198 lines, the emulator log holds 9223 lines of the same repeated text (T140: a stream of `OVERFLOW IN  0`): the run was cut on DTSS-Win (stop by the user) and not on the emulator: the hang/endless class, not comparable by the rule of the acceptance.
- T198 (program with 60 lines of `PRINT 1`): DTSS-Win prints `PROGRAM NOT SAVED--T198` before the run; the emulator log has not that line. Executive rule missing in the simulated time-sharing layer; sent to ge235.
So 99 of 106 equal, 5 not comparable, 1 real difference (T198), 1 log format.

**B01-B14**: your reading holds. B10: the three differing lines. Cases 2 and 3 are an arithmetic error of the internal emulator, reproduced alone: `PRINT -5-3` prints -4 (DTSS-Win -8), `-5+(-3)` prints -4, `-7+(-1)` prints -4 while `-5+3`, `5-3`, `-2-3` are right: a negative result whose magnitude reaches 8 loses its carry (the AAU add of two negative terms). Case 1 (`1E-10-3` prints `-3.` on DTSS-Win, `-3` on the emulator): rounding of the sum, to be settled by ge235. Both sent to ge235 (owner).

## Files (md5)

tools/emulators/harness/dtss_bytecompare.py 68354e56fab3899f82e33bca4b914048

## Decisions to log

None.

## Not verified

The cause of the T198 line; the cut of the five endless runs on DTSS-Win (read from the line count only).
