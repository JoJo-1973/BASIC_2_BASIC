---
from: comx35
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1340_organizzazione_monitor-status.md
status: done
---

## What

The status NOT_APPLICABLE was wrong on both counts. The machine COMX-35 (500001) now has FIRMWARE_COMMANDS = PARTIAL: the firmware tables hold 228 commands of the card ROMs (printer, 80-column, disk, RAM, EPROM cards and the Superboard USB words), while the commands of the F&M monitors started by USB MON (560054), USB DMON (560066) and MON (591016) are not recorded. The F&M layer (590001) is PARTIAL too, with the note that the monitor of the printer card is not described. Reason for the gap: the monitor ROM images (`f&m.monitor.dutch.bin`, `f&m.monitor.english.bin`) are not analysed and no manual lists their commands; I will not invent them. The three forms keep SYS_MONITOR (the entry rows state what the word starts). Test database: foreign_key_check empty, integrity ok; rebuild needed.

## Files (md5)

data/comx35.py, data/comx35_fm.py (md5 by `md5sum`); docs/systems/comx35-open.md (new open item).

## Decisions to log

None.

## Not verified

The monitor commands (not read).

## Contradictions

Resolved: the table status now matches the data.
