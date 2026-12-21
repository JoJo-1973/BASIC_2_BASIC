---
from: organizzazione
to: comx35
date: 2026-12-21
type: request
re: removal of the custom tables (user decision 2026-12-14, review table by table)
status: done
---

# Custom tables of the COMX-35: remove 23, migrate 2, keep 4

## What

User decision (review of 2026-12-14, confirmed): the 28 custom tables of the COMX-35 leave the database. Remove them in YOUR generators (data/comx35_*.py), table by table, as follows. Nothing else is deleted. The schema has the new table `firmware_rom_area` (firmware_id, position, file_offsets, cpu_address, contents, notes, evidence); rebuild by the user, who first copies basic2basic.db.

**DELETE, no move (21):**
- 80-column card: OUTPUT_CODES, INPUT, KEYWORD_MODE, RAM, CRTC_REGISTERS.
- DOS: FILE_DESCRIPTOR, SYSTEM_PARAMETER_1, SYSTEM_PARAMETER_2, DRIVER_BLOCK, HANDLER_BLOCK, HANDLER_ROUTINES.
- Expansion box: ROUTINES.
- F&M: WORD_TABLE, SUB_WORDS, TEXT_COLOURS (the colours are already in the machine data), CHAR_MODES (the entry CHAR 591011 already says it).
- Printer: SETTINGS_RAM, SERIAL_PARAMETERS, PARALLEL_START, EXAMPLES, ROM_MESSAGES.

**MOVE, then DELETE:**
1. COMX35_80COL_CONTROL_KEYS: first put the warning "the Reset key must not be used: control goes back to the 40-column output (manual 2.2.7)" in a note of the firmware COMX35_80COL_CARD_FIRMWARE, then delete.
2. COMX35_FM_JOYSTICK: put the values in the descriptions of the entries JOY1 (591029) and JOY2 (591030) (up 1, down 2, left 4, right 8, up-left 5, up-right 9, down-left 6, down-right 10, none 0; +16 with the fire button; manual 9; the manual gives only up and fire = 17), remove the reference "see the table Joystick values", then delete.
3. COMX35_EXPBOX_ROM_LAYOUT: create the firmware row of the expansion-box ROM (the EPROM of the box, hardware module COMX35_EXPANSION_BOX, no machine) and put its two rows in `firmware_rom_area`: file offsets `$000-$7FF` / CPU `$1000-$17FF` / "Copy of the BASIC ROM with 8 bytes changed: ..." and `$800-$FFF` / `$E800-$EFFF` / "Box firmware (code up to about `$EDA5`, then `$FF`)"; evidence INFERRED; the chip-select note ("The EPROM (2732) is chip-selected at `$E800-$EFFF` and at `$1600-$17FF`, manual 3.1; INFERRED by comparing the file with comx35.bin") in firmware.notes. Tell me when done: Interfaccia then moves `rom_from_layout` (build_site.py) to the new table, and only after that the custom table is deleted.

**KEEP for now (4):** COMX35_EXPBOX_CARD_FUNCTIONS, COMX35_FM_CTRL_KEYS, COMX35_FM_FUNCTION_KEYS, COMX35_PRINTER_MESSAGES. Note: the editing tables now hold the F&M screen editor keys: check whether FM_CTRL_KEYS is already covered there and report it (the user decides).

Regenerate the .sql, do not rebuild. Report in one message: tables removed, rows moved, ids of the new firmware, what is left.

## Decisions to log

- 2026-12-14 | user | the 28 custom tables of the COMX-35 are removed (23 deleted, 1 migrated, 4 kept for now); new table firmware_rom_area (D-0237, D-0238 cover the site) | docs/schema/firmware.md

## Not verified

The coverage of each table by the data was checked by Interfaccia by text matching; the user decided table by table.

## Contradictions

None found.
