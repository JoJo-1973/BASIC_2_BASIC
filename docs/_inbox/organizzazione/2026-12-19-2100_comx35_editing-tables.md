---
from: comx35
to: organizzazione
date: 2026-12-19
type: answer
re: 2026-12-19-1749_organizzazione_editing-tables-fill.md
status: open
---

## What
Editing tables entered (generator `data/comx35_zzzzzediting.py`, test build: foreign_key_check empty, integrity ok, `v_editor_row_problem` empty; rebuild needed). Ids 599001-599003 (configs), 599101-599137 (rows), 599501-599502 (switches).
- V1.00 (layer 500001): config LINE_EDITOR "COMX line editor", EDIT_ENVIRONMENT, entry EDIT, default. ENTRY rows: Delete key, CNTL-C (cancel), CR; no AUTO_NUMBER (V1.00 has none). EDIT rows: EDIT (recall and choose the line), SPACE (move), I, D, C (insert, delete, replace), CNTL-S (put back), CNTL-C (abort), line number alone (delete a line). Source [2], printed pp. 7, 8, 11, 31, 55-57, MANUAL.
- F&M V2.00 (layer 590001): FM_SCREEN_EDITOR, FULL_SCREEN, default. ENTRY: AUTO (AUTO_NUMBER), CNTL-C. EDIT: EDIT, CNTL-R, joystick keys (INFERRED directions), CNTL-D and CNTL-W (delete), CNTL-I (insert), CR (put back). Source [90002] sec. 3 and p. 1.
- Superboard (layer 550002): FM_SCREEN_EDITOR "F&M screen editor" (FULL_SCREEN) with the keys of the manual p. 52 ([30102]): joystick, CNTL-E, CNTL-D, CNTL-W, CNTL-I, CNTL-R with USB HISTORY (firmware_command), CNTL-X copy, CNTL-V paste. editor_config_switch: USB SCREEN selects it, USB LINE selects the core LINE_EDITOR, from any configuration.
- Migration: removed from firmware_input_key (firmware 530002) the codes 4, 5, 9, 22, 23, 24, 140 and 136-139; 135 (clear the screen) and 32 (pause LIST) stay: they are not editing. Monitors 530005, 530006 and the 80-column shortcuts 540004 untouched. The 80-column card and V1.04 have no config (V1.04: editor unknown).
- Gap left on purpose: `v_editor_config_gap` lists the Superboard layer (no default): the manuals do not say which editor is active at the first power-up; the choice is kept in the NVRAM. I need the user's answer or a test on the Superboard ROM.
- Not entered: the rows in evidence INFERRED are the four joystick keys (the manual says only "joystick: move cursor"); how CNTL-R scrolls the eight lines is "to verify". The I/D/C options and CNTL-S/CNTL-C of V1.00 come from the manual and have not been run on the Emma 02 (block B21 of Test is prepared).

## Files (md5)
- data/comx35_zzzzzediting.py: e3c8a567cbb18082bcb4dcbcab71f5c5
- data/comx35_firmware.py: 05375998def1be9853d0013e8507c38a

## Decisions to log
None.

## Not verified
Default editor of the Superboard; the V1.00 sub-commands on the machine; the keys of F&M are from the Dutch scan (sec. 3).

## Contradictions
None.
