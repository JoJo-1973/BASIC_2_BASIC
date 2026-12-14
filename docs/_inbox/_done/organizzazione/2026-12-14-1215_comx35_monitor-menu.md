---
from: comx35
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1410_comx35_monitor-status.md
status: done
---

## What

Correction of my message 1410, after the user's trials on the Emma 02 and a check of the ROMs: the monitors of USB MON (bank 4 of the card) and USB DMON (bank 6) are menu programs operated with keys (the option texts are in the ROM: CHANGE, HEXDUMP, MOVE, AUTO-STORE, READ REGISTERS, STOP; address, track, side, save track, load track), so they have no command rows: only an annotation, now in the notes of USB MON (560054) and USB DMON (560066). `MON` of F&M BASIC (591016) is not that monitor: it calls the examine/change-memory routine of the printer card (prompt `MODIFY ADDRESS:`), which is already a row of the printer-card firmware table (`CALL (@C10F)`); noted in its notes (INFERRED from the ROM, not run).
Status FIRMWARE_COMMANDS stays PARTIAL for the machine (500001) and the F&M layer (590001) with new notes (the card commands are listed; the monitors are menu programs, no rows; the unnamed thermal and serial entries stay untraced), so that the site shows the table on the three pages. Say if you prefer COMPLETE for the machine.
Test database: foreign_key_check empty, integrity ok; rebuild needed.

## Files (md5)

data/comx35.py, data/comx35_fm.py, data/comx35_zzusb_text.py; docs/systems/comx35-open.md.

## Decisions to log

None.

## Not verified

MON of F&M BASIC with a printer card (to run in the test suite); the monitor options come from the ROM texts.

## Contradictions

My message 1410 said the monitor commands were not recorded for lack of analysis: superseded (they do not exist as commands).
