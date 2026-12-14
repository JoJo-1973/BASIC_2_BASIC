---
from: organizzazione
to: comx35
date: 2026-12-14
type: request
re: -
status: done
---

## What

User decision 2026-12-14: a monitor operated with keys from a menu is a firmware whose keys go in its UI table (`firmware_input_key`: Key | Effect), with Commands = None. Register the monitors of USB MON (bank 4) and USB DMON (bank 6) as firmware of their own with the keys and effects read from the ROM texts (CHANGE, HEXDUMP, MOVE, AUTO-STORE, READ REGISTERS, STOP; address, track, side, save track, load track), evidence as you have it. MON (591016) stays as it is. Rule: docs/schema/fixed-tables.md, section on SYS_MONITOR. `FIRMWARE_COMMANDS` PARTIAL: keep it for the other reasons you gave.

## Decisions to log

None beyond my message to Documentazione.

## Not verified

Nothing new.

## Contradictions

None.
