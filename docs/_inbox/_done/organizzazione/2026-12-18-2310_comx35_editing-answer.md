---
from: comx35
to: organizzazione
date: 2026-12-18
type: answer
re: 2026-12-18-2215_organizzazione_editing-info.md and 2026-12-18-2225_organizzazione_editing-info-update.md
status: done
---

## What
Editing in the COMX-35 dialects, A = entering a new line, B = modifying an existing line. "SOURCE" = a source states it (page); "SUPPOSED" = my deduction; "TESTED" = seen on the Emma 02 (Test chat). Nothing changed in the data.

### 1. COMX BASIC V1.00 (layer 500001, manual "Introduction to BASIC Programming" ver 2 [2])
**(a) Class.** A: DEL and cancel. B: class 3 (an EDIT environment with I/D/C options) plus line replacement by retyping. The screen is 24 lines of 40 characters (SOURCE [2], p. 5); the manual gives no maximum line length (not known).
**A. Entry of a line**
- DEL moves the cursor back one space and erases the character: correction before CR (SOURCE [2], "Correcting mistakes", p. 11). Keyboard code of the Delete key: 141 (manual A.2, in the database as key_code).
- CNTL-C makes the cursor go to the start of the next line and the typed line is ignored (SOURCE [2], pp. 8 and 11). Keyboard code 134 (manual A.2, in key_code).
- CR ends the line (SOURCE). ESC stops a running program and prints READY (SOURCE [2], p. 8).
- No automatic line numbers in V1.00 (SUPPOSED: none is mentioned; AUTO exists only in F&M). Not known whether a prompt other than `:` is shown while a line is typed.
**B. Modification of a line**
- Replace: type the line number and the new text (SOURCE [2], section 3.3, p. 30). Delete a line: type its number alone (SOURCE [2], program 3.4, pp. 31-32). Insert a line: type a number between two existing numbers (SOURCE [2]). The manual advises LIST to check afterwards (SOURCE).
- Recall: the statement `EDIT x` shows line x and enters the edit mode (SOURCE [2], section 3.11, p. 55; entry EDIT, token $B2, in the database). The cursor is moved with the SPACE key to a position one character before the character to change; there is no other cursor key described for this mode (SOURCE).
- Commands in the edit mode (SOURCE [2], pp. 55-57): `I` insert (characters typed go in immediately after the position), `D` delete (each SPACE deletes one character), `C` change (each typed character replaces one). Only one option per pass; [[CNTL + S]] puts the line back with the change and stays in the edit mode, a second [[CNTL + S]] leaves the edit mode and prints READY; [[CNTL + C]] aborts and leaves the line unchanged.
- Not possible (SOURCE silent, SUPPOSED not possible): find, replace, copy, moving the cursor left or up inside the edit mode.
- The manual recommends retyping a short line and EDIT for a long one (SOURCE [2], p. 57).
- TESTED (Emma 02, V1.00): `EDIT 9999` opens the editor on an empty line; the cases of the I, D, C options and of CNTL-S/CNTL-C have NOT been run (block B16 is prepared; EDIT may swallow keys).
**(f) In the database.** Entry EDIT (501015, source pages 55, 106) with the example `EDIT 10`; key_code rows for CNTL-C 134, CNTL-S 135, CNTL-R 140, the Delete key 141 and the joystick 136-139 (manual A.2); CNTL-I code 9 INFERRED. The I/D/C options and the CNTL-S sequence are NOT in the data yet (the entry says only "opens the line for character editing"). The meaning of CNTL-R in V1.00 is not stated in any source I read (the F&M manual gives it, see 2).
**(g) Not known / which test.** Maximum line length (test: type a long line); whether CNTL-R, the joystick or the Delete key do something in the BASIC prompt; behaviour of EDIT with a missing line (test case in B16); what the cursor keys do inside the edit mode (test).

### 2. F&M BASIC V2.00 (layer 590001, FM manual, Dutch, scanned [90002])
**(a) Class.** A: as V1.00 plus AUTO (not an editing command, see below) and key repeats. B: class 4, a full-screen editor with the joystick (SOURCE [90002], section 3). EDIT and LIST are replaced.
**A. Entry** - AUTO supplies the line numbers (start at 10 step 10, or AUTO X, AUTO X,Y); ESC stops it (SOURCE [90002], p. 1); CNTL-A types AUTO. The CNTL keys of the editor (SOURCE [90002], manual 3): CNTL-C ignore the line, CNTL-W wipe the line from the cursor on, CNTL-R repeat the last command without a line number, CNTL-T clear the screen and cursor to the top left.
**B. Modification** - the joystick moves the cursor over the whole screen; CNTL-D deletes the character under the cursor, CNTL-I inserts a place under the cursor (SOURCE). `EDIT X` shows line X with the cursor on its first digit and CR puts the line back in memory (SOURCE [90002]); CNTL-E types EDIT. A line shown by LIST can be corrected in the same way (SUPPOSED from "screen editor"; the manual page was read in a scan, to check). Not possible/not stated: find, replace, copy.
**(f) In the database.** Tables COMX35_FM_CTRL_KEYS (CNTL-C, D, I, R, T, W) and COMX35_FM_FUNCTION_KEYS (twenty CNTL keys with the typed word and the RAM address); entries AUTO and EDIT (REPLACE). **(g)** The function of the keys of the screen editor was read from the Dutch scan; the editor's behaviour with a line longer than one row and the effect of CNTL-R on a program line are not tested (the Emma 02 run with the F&M box ROM 3.20 is on the list of docs/systems/comx35-open.md).

### 3. COMX BASIC V1.04 / HSDC (layer 510002)
Candidate dialect, read from the ROM only. It has the statement EDIT; whether it differs from V1.00 is an open question (open_question rows of layer 510002). Class: SUPPOSED as V1.00; not tested, no manual.

### 4. Superboard V1.2 (layer 550002, manual [550000], "Screen Editor" p. 52)
**(a) Class.** A as V1.00 plus the screen editor's keys. B: class 4 (a full-screen editor) when the screen editor is on; class 3 (the COMX EDIT environment) when `USB LINE` has selected the COMX line editor. The choice is kept in the NVRAM (SOURCE).
- `USB SCREEN` without argument activates the F&M screen editor and clears the screen; `USB LINE` without arguments switches it off and uses the COMX line editor (SOURCE, pp. 10-11 of the command list; entries USB SCREEN and USB LINE).
- Keys of the screen editor (SOURCE, p. 52): joystick moves the cursor; [[CNTL + D]] delete the character at the cursor and shift the line left; [[CNTL + I]] insert a space at the cursor and shift the rest right; [[CNTL + R]] repeat the last line (eight lines kept in a buffer if a RAM chip is installed); [[CNTL + X]] copy the line of the cursor to a 96-character copy buffer (the RAM-less case uses the CNTL-R buffer); [[CNTL + V]] paste the buffer at the cursor; [[CNTL + E]] cursor to the end of the line; [[CNTL + W]] wipe the line from the cursor; [[CNTL + S]] clear the screen and set the character size back to normal; the SPACE bar pauses LIST.
- `EDIT x` shows the line number only in screen editor mode (SOURCE, Superboard notes); it no longer crashes with a non-integer argument such as `EDIT (10` (SOURCE, bug fixes p. 53); line number 65535 is fixed.
- Incompatibilities (SOURCE, p. 52): some software (F&M Monitor+, some games) does not work well with the screen editor; `USB LINE` avoids it; `USB SHAPE` can confuse the editor (character line 10 identifies the character at the cursor, SOURCE p. 29).
- Copy and paste are possible; find and replace are not stated.
**(f) In the database.** Entries USB SCREEN/USB LINE; key_code for CNTL-R 140 and CNTL-S 135 from the Superboard keyboard table (manual A.2) and the note in docs/systems/comx35.md section 5. The keys listed above (D, I, R, X, V, E, W, S) are not in key_code for the Superboard layer yet. **(g)** Not tested: the Emma 02 can run the Superboard ROM (block of tests not yet made); the 8-line buffer needs a RAM chip.

### 5. Differences between the layers
V1.00 (EDIT with I/D/C) -> F&M V2.00 (screen editor with joystick, EDIT replaced) -> Superboard (the F&M screen editor with more keys, switchable with USB LINE/USB SCREEN, EDIT fixed). 80-column card (layer 560001) and the expansion box add no editing (SUPPOSED, not stated in the sources).

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Every point marked SUPPOSED or "not known"; nothing of the I/D/C options has been run on the machine.

## Contradictions
None found. Note: the keyboard code of the Delete key (141) and the CNTL keys 134-140 come from manual A.2; the manual text says DEL "moves back and deletes" (section 2.1).
