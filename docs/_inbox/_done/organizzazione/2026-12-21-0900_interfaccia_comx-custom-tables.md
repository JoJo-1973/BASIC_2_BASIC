---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: request
re: last four custom tables of the COMX-35 and the description of error 248 (for comx35)
status: done
---
## What
The user approved on mockups, one by one, the removal of the last COMX custom tables (D-0319). Request for the owner chat comx35, who removes each table once its data sit in the target.

1. `COMX35_FM_CTRL_KEYS` (595001, 6 rows) -> rows of the editor configuration 599003 (FM_SCREEN_EDITOR, layer 590001). Five of the six keys are already there (CNTL+C cancel line, CNTL+R recall, CNTL+D delete character, CNTL+W delete to end of line, CNTL+I insert). Missing: CNTL+T clear screen, operation `CLEAR_SCREEN` (new in the editor operations, id 17). Then delete the table.
2. `COMX35_FM_FUNCTION_KEYS` (595002, 20 rows: AUTO, RENUMBER, EDIT, FORMAT, GOTO, INPUT, J-ON, KEY, LIST, MUSIC, NOISE, CPOS, PRINT, QUIT, SCREEN, RUN, VOLUME, BLOAD, COLOR, BSAVE) -> `key_code` rows in the F&M layer: modifier CNTL, the letter, `keyword_id` of the word, `operation`/`redefines_id` over the base layer 500001 (which gives the graphic symbols). The keyboard-codes table shows a note: the words are those at power-up; each word is kept in a RAM table from `$44A1`, one cell per letter, changed with POKE. Not verified: the meaning of `n` in `POKE (@44A1,n)` ... `$44BA` (comx35 to check on the source).
3. `COMX35_EXPBOX_CARD_FUNCTIONS` (575001, 21 rows, CARD Tm / CARD Pm): no migration. The functions are already `firmware_command` with `firmware_access` (CARD Tm in `data/comx35_firmware.py`, CARD Pm and P7/P9/P11 `NOT_ASSIGNED` in `data/comx35_zzcards.py`), with source and page. comx35 compares the descriptions with the table before deleting it. `COMX35_EXPBOX_ROM_LAYOUT` (575002) goes too (the site reads `firmware_rom_area`, see my message of 2026-12-21 0250).
4. `COMX35_PRINTER_MESSAGES` (585001, 6 rows) -> warnings, with the schema of my message `2026-12-21-0850_interfaccia_warning-class-schema.md` (D-0318): DEVICE BUSY OR OFF, DEVICE NOT READY, ACKNOWLEDGE FAULT become WARNING / ESCALATES to PRN_ERR_248. The ROM addresses of the messages are dropped (user). DEVICE BUSY, PAPER EMPTY, DEVICE NOT SELECT, CHECK DEVICE HIT ANY KEY TO CONTINUE: comx35 reads when each one appears before filing it (the table has one text for all). NO-SUCH-COMMAND (CALL with n from 11) stays an error.

### Description of error 248 (PRN_ERR_248, `data/comx35_printer.py`, MESSAGES)
References in the old form ("The manual (3.c)", "(5.1.c)") -> numbered (A26); text trimmed (no "BASIC goes on normally", no date, no repeated message). Approved text:
> The printer is not ready (parallel card, after the key press that follows the driver messages): the program stops. Tested on the Emma 02 with `printer.bin` and with the F&M printer ROM 1.2: `CARD P2` ends with this error at the first and at the second call. The manual gives error 80 for this case. [80002] sec. 3.c The serial card has the same text in the manual; not tested. [80002] sec. 5.1.c

Once the warnings exist (point 4) the parenthesis goes: "A warning of the driver that is not solved ends here", with a link to the warnings (user, 2026-12-21).

## Decisions to log
D-0319 (already in docs/DECISIONS.md).

## Not verified
Meaning of `n` in the POKE of the F&M function words; when the four remaining driver messages appear; whether the descriptions of the card functions in the firmware sheets say the same as the table.

## Contradictions
None.
