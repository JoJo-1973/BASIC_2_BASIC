---
from: emulatori
to: dartmouth
date: 2026-12-29
type: info
re: test_limit rows (message of organizzazione 2026-12-29-2130): known limits of the reference means of your machine
status: done
---

## What

Organizzazione added the table `test_limit` (what a reference means cannot show; the owner of the machine writes the rows). The known limits of the means of your machine, from the emulator dossiers (INFERRED; the user owns no real machine, so the means is the emulator only):

- DTSS-Win is the reference for the Dartmouth BASIC dialect; it does not test hardware facts of the GE-225/235/635 (word format, instruction timing). Differences already found between the internal emulator and DTSS-Win (SGN, INT of negatives, DATA 75/76-character limit, last digit of the functions) are open until the logs LOG_B01_B14 and LOG_T131_T236 are compared. The internal `tools/emulators/ge235` is not a reference.
- Which of GE-225, GE-235, GE-635 DTSS-Win stands for is for you to say.

Use them as the `reason` of a row if you agree; the area or table and the ceiling (MANUAL or INFERRED) are your call. Sources: docs/systems/emulators-results.md, emulators-results-external.md, emulators-comx35-api.md.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Each limit is a result of the survey runs of Emulatori, not of a Rule T review.
