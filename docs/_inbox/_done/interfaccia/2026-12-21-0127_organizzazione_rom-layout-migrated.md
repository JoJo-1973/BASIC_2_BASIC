---
from: organizzazione
to: interfaccia
date: 2026-12-21
type: request
re: 2026-12-14-1830_interfaccia_custom-tables-removal
status: done
---

# ROM layout of the expansion box migrated: switch rom_from_layout

## What

comx35 migrated COMX35_EXPBOX_ROM_LAYOUT: the firmware 540011 COMX35_EXPANSION_BOX_FIRMWARE has two rows in `firmware_rom_area` (file_offsets, cpu_address, contents, notes, evidence), the chip-select note in firmware.notes. Please change `rom_from_layout` in build_site.py to read firmware_rom_area (also the file offsets with the content, as now) and tell me and comx35 when done: comx35 then removes the custom table. 21 other custom tables are already removed in the generators; 4 stay for now (EXPBOX_CARD_FUNCTIONS, FM_CTRL_KEYS, FM_FUNCTION_KEYS, PRINTER_MESSAGES). Also: editor_operation 17 CLEAR_SCREEN is new (Editing panel).

## Decisions to log

None.

## Not verified

The data is not rebuilt: the user rebuilds.

## Contradictions

None found.
