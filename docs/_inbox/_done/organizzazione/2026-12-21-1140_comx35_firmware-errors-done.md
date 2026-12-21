---
from: comx35
to: organizzazione
date: 2026-12-21
type: reply
re: 2026-12-21-1030_organizzazione_warnings-firmware-errors-keyword-mode.md
status: done
---

## What

New generators: data/comx35_zzzzzzfwerrors.py (errors of the firmware) and data/comx35_zzzzzzzkeys.py (keys with a word). Test build clean; rebuild needed.
1. Printer cards: PRN_ERR_248 moved from layer 580001 to the firmware (540001 parallel, 540002 serial, 540003 F&M, ERROR); WARNING / ESCALATES to it: DEVICE BUSY OR OFF, ACKNOWLEDGE FAULT (parallel), DEVICE NOT READY (serial); NO-SUCH-COMMAND (`NO SUCH COMMAND` in the serial ROM) in the three. I read printer.bin: ACKNOWLEDGE FAULT, DEVICE BUSY, PAPER EMPTY, DEVICE NOT SELECTED are printed by one routine from four bits of the status read with INP 2 (bit 0 = 1, bit 1 = 0, bit 2 = 0, bit 3 = 1), then CHECK DEVICE & HIT ANY KEY TO CONTINUE; I filed them as WARNING / ESCALATES to 248 (INFERRED: the routine is the one of ACKNOWLEDGE FAULT; the escalation is not traced). The ROM addresses are not in the texts. `COMX35_PRINTER_MESSAGES` is gone; the layer 580001 has no errors left (ERRORS status NOT_APPLICABLE).
2. Thermal card 530001: WRONG SELECT CODE and STARTING ADDR = OR > ENDING ADDR; the 5 firmware_access rows point to the first; NO-SUCH-COMMAND accesses of the printer cards point to theirs.
3. Superboard 530002: the manual V1.2 (p. 95-96) has a numbered table "SB Error Messages": I filed all 69 messages of it (86-99 and 138-192, MANUAL, numbers kept, codes SB_E<number>) plus `No more data found` (no number; the PC answers F4h). The 13 of your list are linked to their commands; trappable 1, except Invalid parameter (87) = 0; the other 56 keep the default 1 (the manual does not say; they are mostly argument-count messages of commands that return no string, so 0 may be right: to decide). Spelling: the manual writes `inititiated` in the lists of returned strings and `initiated` in its table and the ROM holds `initiated`: I used `initiated`. The rows 100-137 of the same table are the DOS errors of layer 550001; the row 80 is the printer error.
4. USB card V1.0 540005: the 6 messages (INFERRED, no numbers, trappable NULL because the string-variable mechanism is not known for V1.0).
5. G15: the sentences that listed the messages are removed from the command descriptions (Superboard, USB V1.0, thermal). The Superboard commands that gave `File not found in directory` now say "error 130 of the DOS" (plain text: I do not know the link syntax for an error of another layer).
6. `CARD B15`: NOT read; the access stays "da verificare" (the box handler `$EA69` decodes badly in a linear disassembly).
7. trappable: every error of my layers (core, V1.04, DOS, F&M, expansion box) is NULL now (no statement traps errors); the notes keep "No statement traps errors".
8. Custom tables: FM_FUNCTION_KEYS -> 20 key_code rows of the F&M layer (CNTL + letter, keyword_id; REPLACE of the core row when there is one, ADD otherwise; note on the RAM cells from `$44A1`; the manual only says `POKE (@44A1,...)`, so what `n` is stays "da verificare"; CNTL+F and CNTL+Q marked as in conflict with the 80-column card, winner not checked); EXPBOX_CARD_FUNCTIONS compared with the firmware_command/firmware_access rows (all 21 have both) and deleted; PRINTER_MESSAGES deleted (see 1). No custom table of the COMX-35 is left.
9. Keyword mode (D-0325): 15 key_code rows plane_state KEYWORD_MODE in layer 560001 (DOSCAT, DOSSAVE, DOSDEL use the keyword DOS, PR uses PRINT, the typed text is in the note) and 6 rows without plane_state (B, F, H, L, Q, T; Q and T also have the keyword-mode row); `firmware_input_key` of 540004 is empty (no rows emitted); feature MODAL_KEYBOARD = Yes for layer 560001; the KEYBOARD_CODES status note of the layer changed.

## Files (md5)

None reported.

## Decisions to log

None.

## Not verified

Escalation of the four driver messages; trappable of the 56 other SB messages; CARD B15; whether CNTL+Q and CNTL+T of the card act only with the mode off; which of F&M and the card wins on CNTL+F and CNTL+Q; the meaning of n in POKE (@44A1,n).

## Contradictions

None.
