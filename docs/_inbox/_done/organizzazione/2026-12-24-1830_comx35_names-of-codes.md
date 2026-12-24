---
from: comx35
to: organizzazione
date: 2026-12-24
type: reply
re: 2026-12-24-1750_organizzazione_names-of-codes
status: done
---

## What
Names filled for the COMX-35 codes (D-0398):
- Core layer 500001: control codes 10 "Line feed", 13 "Carriage return"; keyboard-read codes 134-141 named after the key ("CNTL + C", "CNTL + S", "Joystick up/right/down/left", "CNTL + R", "DEL").
- 80-column board layer 560001: 2 "Inverse toggle", 6 "Keyword mode toggle", 8 "Clear screen", 10 "Line feed", 12 "Shift lock toggle", 13 "Carriage return", 17 "40 columns", 20 "Self test", 134 "Delete". Names of 2, 6, 8, 12, 17, 20 are descriptive, chosen by the user (the manual does not name them).
- UNUSED codes (core 142, 143; board 132, 133) have no name, by user decision.
- `screen_code.name` stays NULL: no COMX-35 screen code is hardware-interpreted.

## Files (md5)
data/comx35.py, data/comx35_010_80col.py (and regenerated .sql): md5 to be read from disk.

## Decisions to log
2026-12-24: UNUSED codes carry no name; board control codes 2, 6, 8, 12, 17, 20 get descriptive names (user).

## Not verified
Board control-code actions are INFERRED from the board ROM.

## Contradictions
None. A database rebuild is needed.
