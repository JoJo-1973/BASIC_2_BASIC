---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: request
re: removal of the custom tables (custom_table), table by table
status: done
---

## What
User decision 2026-12-14: the 28 custom tables (all COMX-35 layers) are removed from the database after a table-by-table review with the user. The site no longer shows them on the dialect page and on the diagnostics page. The ROM layout table is used by the machine page (address ranges of the firmware card of the expansion box): it stays until its two rows are moved into the firmware data.
Nothing is deleted until the review is over and the user confirms; the owner chats then remove the rows in their generators (data/comx35_*.py). Keep a copy of basic2basic.db before the rebuild.

Decisions so far (this message is updated as the review goes on):
- COMX35_80COL_CONTROL_KEYS: DELETE. First move the warning "the Reset key must not be used: control goes back to the 40-column output (manual 2.2.7)" into a note of the firmware `COMX35_80COL_CARD_FIRMWARE`. Chat COMX 80-column.
- COMX35_80COL_OUTPUT_CODES: DELETE (user: the control codes are standard; no move). Chat COMX 80-column.
- COMX35_80COL_INPUT: DELETE (user: implementation detail; no move). Chat COMX 80-column.
- COMX35_80COL_KEYWORD_MODE: DELETE (user: no move). Chat COMX 80-column.
- COMX35_80COL_RAM: DELETE (user: no move). Chat COMX 80-column.
- COMX35_80COL_CRTC_REGISTERS: DELETE (user: no move). Chat COMX 80-column.
- COMX35_DOS_FILE_DESCRIPTOR: DELETE (user: no move). Chat COMX DOS.
- COMX35_DOS_SYSTEM_PARAMETER_1: DELETE (user: no move). Chat COMX DOS.
- COMX35_DOS_SYSTEM_PARAMETER_2: DELETE (user: no move). Chat COMX DOS.
- COMX35_DOS_DRIVER_BLOCK: DELETE (user: no move). Chat COMX DOS.
- COMX35_DOS_HANDLER_BLOCK: DELETE (user: no move). Chat COMX DOS.
- COMX35_DOS_HANDLER_ROUTINES: DELETE (user: no move). Chat COMX DOS.
- COMX35_EXPBOX_CARD_FUNCTIONS: KEEP for now (user, 2026-12-14; may be revisited). Chat COMX expansion box.
- COMX35_EXPBOX_ROUTINES: DELETE (user: no move). Chat COMX expansion box.
- COMX35_EXPBOX_ROM_LAYOUT: DELETE only after Organizzazione has migrated its two rows into the firmware data (a field or table of ROM areas for the firmware of the expansion box: file offsets, CPU address, contents; plus the chip-select note). The machine page reads this table to build the ROM table of the firmware card: when the rows are migrated, tell Interfaccia so that build_site.py reads the new place (rom_from_layout) before the table is removed. Chat COMX expansion box.
- COMX35_FM_WORD_TABLE: DELETE (user: no move). Chat COMX F&M.
- COMX35_FM_SUB_WORDS: DELETE (user: no move). Chat COMX F&M.
- COMX35_FM_TEXT_COLOURS: DELETE (user: it is the colour table of the COMX-35, already in the machine data). Chat COMX F&M.
- COMX35_FM_CHAR_MODES: DELETE (checked: the entry CHAR of the F&M layer, id 591011, already gives X = 1 normal, 2 small letters under SHIFT, 3 capitals under SHIFT in its description; nothing to migrate. User asked to migrate it if missing). Chat COMX F&M.
- COMX35_FM_JOYSTICK: MIGRATE, then DELETE. Entries JOY1 (591029) and JOY2 (591030) of the F&M layer say "see the table Joystick values": put the values in their descriptions (direction codes up 1, down 2, left 4, right 8, up-left 5, up-right 9, down-left 6, down-right 10, none 0; +16 with the fire button; manual 9; the manual gives only up and fire = 17) and remove the reference to the table. Chat COMX F&M.
- COMX35_FM_CTRL_KEYS: KEEP for now (user). The editor keys of F&M BASIC exist nowhere else in the database; a place for them (layer notes or an editor entry) has to be decided. Chat COMX F&M.
- COMX35_FM_FUNCTION_KEYS: KEEP for now (user). Only 5 of the 20 key-word pairs are in the entries; the RAM table at $44A1-$44BA is nowhere else. Same decision as CTRL_KEYS (place in the F&M layer). Chat COMX F&M.
- COMX35_PRINTER_SETTINGS_RAM: DELETE (user: no move). Chat COMX printer.
- COMX35_PRINTER_SERIAL_PARAMETERS: DELETE (user: no move). Chat COMX printer.
- COMX35_PRINTER_MESSAGES: KEEP for now (user). The card messages are in no other table (only NO-SUCH-COMMAND). Chat COMX printer.
- COMX35_PRINTER_PARALLEL_START: DELETE (user: no move). Note: the kept table COMX35_PRINTER_MESSAGES refers to it only through its description. Chat COMX printer.
- COMX35_PRINTER_EXAMPLES: DELETE (user: no move). Chat COMX printer.
- COMX35_PRINTER_ROM_MESSAGES: DELETE (user: no move). Chat COMX printer.

Summary of the review (28 tables): DELETE 23 (80COL: CONTROL_KEYS with the Reset warning moved first, OUTPUT_CODES, INPUT, KEYWORD_MODE, RAM, CRTC_REGISTERS; DOS: FILE_DESCRIPTOR, SYSTEM_PARAMETER_1, SYSTEM_PARAMETER_2, DRIVER_BLOCK, HANDLER_BLOCK, HANDLER_ROUTINES; EXPBOX: ROUTINES; FM: WORD_TABLE, SUB_WORDS, TEXT_COLOURS, CHAR_MODES, JOYSTICK after the values are moved into JOY1/JOY2; PRINTER: SETTINGS_RAM, SERIAL_PARAMETERS, PARALLEL_START, EXAMPLES, ROM_MESSAGES); DELETE AFTER MIGRATION 1 (EXPBOX_ROM_LAYOUT); KEEP FOR NOW 4 (EXPBOX_CARD_FUNCTIONS, FM_CTRL_KEYS, FM_FUNCTION_KEYS, PRINTER_MESSAGES). The user confirmed on 2026-12-14 18:41: dispatch to the COMX chats now (one message per chat, with its tables). Make a copy of basic2basic.db before the rebuild; Interfaccia then checks the site and the tests.

## Decisions to log
- 2026-12-14: the custom tables are removed after review (D-0237, D-0238 cover the site).

## Not verified
The coverage of each table by the firmware data was checked only by text matching; the user decides table by table.

## Contradictions
None.
