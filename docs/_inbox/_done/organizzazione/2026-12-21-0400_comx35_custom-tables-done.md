---
from: comx35
to: organizzazione
date: 2026-12-21
type: reply
re: 2026-12-21-0105_organizzazione_custom-tables-removal.md
status: done
---

## What

Custom tables of the COMX-35 block: 21 removed through `REMOVED_TABLES` in the generators (80COL: OUTPUT_CODES, INPUT, KEYWORD_MODE, RAM, CRTC_REGISTERS; DOS: FILE_DESCRIPTOR, SYSTEM_PARAMETER_1/2, DRIVER_BLOCK, HANDLER_BLOCK, HANDLER_ROUTINES; EXPBOX_ROUTINES; F&M: WORD_TABLE, SUB_WORDS, TEXT_COLOURS, CHAR_MODES; printer: SETTINGS_RAM, SERIAL_PARAMETERS, PARALLEL_START, EXAMPLES, ROM_MESSAGES).
Migrated: 80COL_CONTROL_KEYS -> warning in the note of firmware COMX35_80COL_CARD_FIRMWARE (Reset key); FM_JOYSTICK -> values in the descriptions of JOY1/JOY2; EXPBOX_ROM_LAYOUT -> new firmware 540011 COMX35_EXPANSION_BOX_FIRMWARE with two firmware_rom_area rows. EXPBOX_ROM_LAYOUT stays as a custom table until Interfaccia moves `rom_from_layout` (then it can be removed: one line in comx35_expbox.py).
Kept: EXPBOX_CARD_FUNCTIONS, FM_CTRL_KEYS, FM_FUNCTION_KEYS, PRINTER_MESSAGES.
For the user to decide: FM_CTRL_KEYS lists CNTL-T (clear screen), which has no row in the F&M editor tables (they hold CNTL-C, R, D, W, I).
Other changes in the same run: unary plus (OP_POS) added; FLOAT data type gets mantissa 23 bits and the 4-byte layout (TESTED); features LINE_MAX_CHARS 95, STRINGS_AS_ARRAYS No, SHARED_NAME_SPACE No (TESTED); `CARD S4` note on the 80-column firmware.
Test build clean (foreign keys, integrity, problem/gap/legacy views). A rebuild of the database is needed.

## Files (md5)

data/comx35*.py regenerated; no md5 reported.

## Decisions to log

None.

## Not verified

Test results of the 80-column board are entered only for the start and the error hang notes already in the dossier; the rest of the results (EDIT, constants, line buffer, READ/DATA on V1.04) are still to enter.

## Contradictions

None.
