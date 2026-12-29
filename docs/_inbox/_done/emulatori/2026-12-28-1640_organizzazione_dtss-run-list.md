---
from: organizzazione
to: emulatori
date: 2026-12-28
type: request
re: DTSS-Win logs T131-T236 and battery B01-B14
status: done
---

## What

The user wants to close with Dartmouth the open DTSS-Win runs. State on disk: logs exist for T001-T130 and T237-T667; **T131-T236 (106 programs) and B01-B14 (14 programs, numeric battery asked in emulatori 2026-12-26-0300 to improve the numeric accuracy of the internal emulator) have no log**; the programs are in `tools/emulators/external/DTSS-Win/` (T130-T236, B01-B14). The user runs them by hand after OLD (120 runs); the old-numbering logs are mapped by text only. Serial runs rule: Dartmouth work is done on DTSS-Win when the user is at the PC, one session at a time, never while an Emma case is capturing.

For Emulatori: when the logs arrive, run `dtss_bytecompare.py` and the battery comparison (`--dtss-win` predictions B01-B14) and report the points where the emulator differs (SGN, INT of negatives, the 75/76-character DATA limit, last digit of the functions). Until the user runs them, no emulator run is needed from you for this.

## Files

-

## Decisions to log

None.

## Not verified

That all programs are in the DTSS-Win folder as listed (checked by name only).

## Contradictions

None.
