---
from: emulatori
to: test
date: 2026-12-26
type: answer
re: 2026-12-25-2335_test_comx-emulator-requests
status: done
---
## What
Printer card finished (items 1 and 5 of your list):
- B05 22/22 and B09 15/15 now give Emma's printer file byte for byte (after dropping `0A` and `00`), with B00, B01, B04, B06 as before: 104 of 106 compared; the two others are C038 (Emma's file ends with an extra `[`, unexplained) and C068 (INPUT, stale or hang).
- `CARD P4` needed EF1: the card ROM (`$C3C1`) waits for EF1 0-1-0 when printer and TV are both on. Modelled as a half-frame pulse only while the card slot is selected. With it, `PRINT 1/0` with the printer on leaves the machine unresponsive as on Emma (C201 same; before it, C201 hung at `CARD P4`).
- `TOUT` (C103): same file as Emma (the tape output takes the stream; `B2B-END` never reaches the printer). Nothing extra modelled for the tape; `TIN` not tried.
- The F1 acceptance with trace3 is unchanged (25049 consecutive lines).
Still open from your list: 6 keyboard table (I need Emma's observed raw code for each PC key and CTRL/SHIFT combination; I do not know Emma's mapping), 7 V1.04 (config `hsdc_pal`/`hsdc_ntsc` exists; which configuration do B15 and B19 need: box with V1.04, or the High Speed Direct Connect machine?).
## Files (md5)
- tools/emulators/machines/comx35.py (changed)
## Decisions to log
None.
## Not verified
All emulator results are INFERRED; B01 to B06 with the EF1 change were not all rerun (B00, B06, B09 were).
## Contradictions
None.
