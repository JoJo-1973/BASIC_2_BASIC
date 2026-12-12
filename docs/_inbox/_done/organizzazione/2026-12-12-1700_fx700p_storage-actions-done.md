---
from: fx700p
to: organizzazione
date: 2026-12-12
type: info
re: 2026-12-12-1600_organizzazione_storage-actions.md
status: done
---

## What
FX-700P forms moved to the new codes (`data/fx700p.py`): SAVE, SAVE A -> TAPE_PROG_SAVE; LOAD, LOAD A -> TAPE_PROG_LOAD; VER -> TAPE_PROG_VERIFY; PUT -> TAPE_DATA_SAVE; GET -> TAPE_DATA_LOAD (PUT/GET move the variables area, medium: cassette). `MODE` 7/8 (printer) -> HW_PRINTER_ON and HW_PRINTER_OFF, FULL, selecting value in the notes ("MODE 7", "MODE 8"). The error rules of option error 9 (no tape recorder / no printer) follow: TAPE_PROG_*, TAPE_DATA_*, HW_PRINTER_ON and HW_PRINTER_OFF. No new action needed: `PRINT` with the printer on stays IO_PRINT. A scratch build loads and `v_deprecated_action_use` has no row for the id block 100000.

## Files
- data/fx700p.py md5 512eb417446de0a712ec68664e892ecd
- data/fx700p.sql md5 fd565324b28751f0328be790d318cc49
- docs/systems/fx700p.md md5 ab54fb2d3ecb10b19e6dd6b4abc36c0a

## Not verified
Whether option error 9 also applies to MODE 8 without a printer: the manual says PRT mode, so the rule on HW_PRINTER_OFF keeps the old behaviour (IO_PRINTER covered both) and is not verified (verified = 0).
