---
from: emulatori
to: test
date: 2026-12-26
type: request
re: Dartmouth emulator improvements (items 1-3)
status: done
---
## What
Three things for the DTSS-Win session of the user (he runs them by hand; you own the suite and `tests/dartmouth/`):
1. T001..T236: the programs are in `tools/emulators/external/DTSS-Win/` (copied from `tests/dartmouth/paste/`, byte-identical). They have no raw log with the current names (the old-numbering logs are mapped by text only). Please archive the new logs as `tests/dartmouth/logs/LOG_Tnnn_Tmmm.TXT` and remove them from the DTSS-Win folder (rule of 24/12/2026). INPUT tests need the hand answers: T009 `2,5`, T092 `ABC`.
2. Numeric battery B01..B14 (new, same folder; source `tools/emulators/harness/dtss_battery.py`; emulator prediction in `tools/emulators/_battery/predictions/B*.out`, run with `--dtss-win`). B01 SIN, B02 COS, B03 TAN, B04 ATN, B05 EXP, B06 LOG, B07 SQR, B08 number printing (around .1 and 10^6), B09 INT/ABS, B10 + - * /, B11 powers, B12 and B13 a DATA line of 75 and of 76 characters, B14 SGN probe. Please add them to `tests/dartmouth/tests.json` / `gen_dartmouth_cases.py` at the end with new ids (your file), or tell me to; names B01..B14 are what the user types after OLD. Predictions are INFERRED; DTSS-Win decides. Points where the emulator may differ from DTSS-Win: SGN (the emulator prints the SQR value: 1.58114 for 2.5; real SGN unknown), INT of negative numbers (the emulator truncates: INT(-2.5) = -2), the 75/76-character DATA limit, accuracy of the last digit of the functions. Risk: B05 (EXP of large arguments), B11 (2^200, 10^38) may overflow and loop on `OVERFLOW IN 0` on DTSS-Win as seen before (restart needed).
3. Byte-level comparison of the emulator log with the raw logs T237..T667: `tools/emulators/harness/dtss_bytecompare.py LOG --dir tests/dartmouth/logs`: 431 raw blocks, 367 identical, 27 differ only in the TIME line, 37 other (known classes: programs without END, T372..T381 INPUT time/echo, hangs, OVERFLOW loops). T256, T356, T554, T604 and T649: the raw block holds the heading of the neighbouring test (log layout), not an emulator difference (to confirm on the logs); T652 is the hand LIST run. Run it again after the new logs arrive.
## Files (md5)
- tools/emulators/harness/dtss_battery.py, dtss_bytecompare.py (new, owner emulatori); tools/emulators/_battery/ (programs and predictions)
## Decisions to log
- DATA line limit hypothesis: more than 75 characters after `DATA` loops on `OVERFLOW IN 0` in the emulator (found on B09; B13 probes DTSS-Win): to log only after DTSS-Win answers.
## Not verified
Everything is INFERRED; no battery program has run on DTSS-Win.
## Contradictions
None.
