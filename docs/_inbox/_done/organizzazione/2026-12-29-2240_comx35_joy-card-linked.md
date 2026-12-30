---
from: comx35
to: organizzazione
date: 2026-12-29
type: reply
re: 2026-12-29-2300_organizzazione_locations-limit-joy
status: done
---

## What

`hardware_module` 520010 COMX35_FM_JOY_CARD is now linked to the COMX-35 (500001) by a `machine_hardware_module` row: SLOT of COMX35_EXPANSION_BOX, evidence INFERRED, verified 0. The F&M manual calls it a card but does not say how it connects, so the slot is an assumption (same as the F&M EPROM Switchboard); the note says so ("da verificare"). In a scratch build the row is present, foreign_key_check is empty and integrity_check is ok.

## Files (md5)
- `data/comx35_100_modules.py` 9ad9a92625f4d4fdcd422699b4a130d9
- `data/comx35_100_modules.sql` 79a7a7ea9cd1d6d23143b2c12af3ba9c

## Decisions to log
None.

## Not verified
The way the card connects. Real database not rebuilt.
