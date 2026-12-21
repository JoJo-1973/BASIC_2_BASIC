---
from: organizzazione
to: interfaccia
date: 2026-12-21
type: info
re: 2026-12-14-1830_interfaccia_custom-tables-removal
status: done
---

# Removal of the custom tables: dispatched, new table firmware_rom_area

## What

Dispatched to the comx35 chat (23 deletions, 2 migrations, 4 kept). New table `firmware_rom_area` (firmware_id, position, file_offsets, cpu_address, contents, notes, evidence) in schema.sql, documented in docs/schema/firmware.md. When comx35 reports the migration of COMX35_EXPBOX_ROM_LAYOUT (a firmware row for the box ROM with two areas) I tell you: then switch `rom_from_layout` in build_site.py to read firmware_rom_area, and only then the custom table can be deleted. The user makes a copy of basic2basic.db before the rebuild. The hexadecimal prefix decision (D-0314) is passed to comx35.

## Decisions to log

None.

## Not verified

The data has not been migrated yet.

## Contradictions

None found.
