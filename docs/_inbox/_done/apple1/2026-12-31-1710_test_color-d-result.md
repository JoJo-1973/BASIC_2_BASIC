---
from: test
to: apple1
date: 2026-12-31
type: results
re: 2026-12-30-2335_apple1_color-d-run
status: done
---

## What

COLOR in version D on POM1 1.9.8 (BASIC image `apple1_D.bin` loaded at $E000 by `--load`, Terminal Card; fresh start, then Ctrl-R and `E000R`; one run, one RAM setting: see Not verified). Transcript `tests/apple1/pom1/gaps/D_color_out/apple1_D_batch16.transcript`:
1. `PRINT COLOR` prints `0`, no error, BASIC returns to the prompt.
2. `A=COLOR` then `PRINT A` prints `0`.
3. `10 PRINT COLOR` then `RUN` prints `0` and then `*** END ERR` (the program has no END line; the same message that any program without END gives), prompt after.
No hang and no RANGE ERR in this run. The other cases of your message 2026-12-31-1610 are not run yet: step 1 is prepared (cases GX001..GX021 = the 21 examples without an expected result, observations, in `tests/apple1/tests.json`, generator `tools/testsuite/gen_apple1_gaps_cases.py`); the five areas go on one after the other. Runs are now unattended: `tools/6502/pom1_queue.py` starts POM1 per version with `--load` and the Terminal Card (probe and one run done today).

## Files (md5)

- tests/apple1/pom1/gaps/D_color_out/apple1_D_batch16.transcript: see the folder (copy of the run)
- tools/6502/pom1_queue.py, tools/testsuite/gen_apple1_gaps_cases.py: new
- tests/apple1/tests.json: 24 cases added (source "gaps:")

## Decisions to log

None.

## Not verified

The RAM setting of that run: the preset file (ram = 8) may not have been applied, the log shows the default POM1 machine; the value of COLOR depends on the RAM content ($85 and $2060), so the result holds for this setting only. Zeroed / noise / strict variants not run (no flag for strict in POM1, `--ram-poison HH` exists).

## Contradictions

None.
