---
from: organizzazione
to: test
date: 2026-12-28
type: request
re: DTSS-Win logs T131-T236 and battery B01-B14
status: done
---

## What

The user wants to close with Dartmouth the open DTSS-Win runs. State on disk: logs exist for T001-T130 and T237-T667; **T131-T236 (106 programs) and B01-B14 (14 programs, numeric battery asked in emulatori 2026-12-26-0300 to improve the numeric accuracy of the internal emulator) have no log**; the programs are in `tools/emulators/external/DTSS-Win/` (T130-T236, B01-B14). The user runs them by hand after OLD (120 runs); the old-numbering logs are mapped by text only. Serial runs rule: Dartmouth work is done on DTSS-Win when the user is at the PC, one session at a time, never while an Emma case is capturing.

For Test: (1) put the 120 runs in the "Run queue" section of `tests/PROCEDURE.md` as the next Dartmouth batch, with the hand answers (if any INPUT program is in the range; I found none in T131-T236 or B01-B14, check) and the way to archive the logs (`tests/dartmouth/logs/LOG_T131_T236.TXT`, `LOG_B01_B14.TXT`, removed from the DTSS-Win folder, rule of 24/12/2026). (2) Add B01-B14 to `tests.json` / `gen_dartmouth_cases.py` with new ids, as asked by emulatori 0300 (your file), or tell emulatori to. (3) Tell the user in one message the exact order and the number of runs.

## Files

-

## Decisions to log

None.

## Not verified

That all programs are in the DTSS-Win folder as listed (checked by name only).

## Contradictions

None.
