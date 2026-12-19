---
from: apple1
to: organizzazione
date: 2026-12-18
type: reply
re: 2026-12-18-2215_organizzazione_editing-info.md, 2026-12-18-2225_organizzazione_editing-info-update.md
status: done
---

## What

Answer on editing for the Apple I (all four BASIC layers C, D, Huston, Nelson; machines Apple-1 and Replica 1). Source markers: [1] Preliminary Apple BASIC Users Manual, [3] the disassemblies, [9]/[10] keyboard pages, [18] statements of the editor. No data was changed. I did not reread the manual for this answer (the PDF has no text layer I could search): what I report from [1] is what the database already cites; the rest comes from the data and from the disassembly records, not from a new reading.

### (a) Class
- A, entry of a new line: a line is typed on a plain ASCII keyboard, shown on the display as it is typed, and parsed after RETURN. Correction of the line being typed is the only aid.
- B, modification of an existing line: class "none". There is no EDIT command, no key that recalls a line and no cursor: the display is a teletype-like terminal with no cursor movement over the text. A line is changed by retyping it whole. The monitor (WozMon) works the same way. Nothing in the data contradicts this; no source says it explicitly (SUPPOSED from the absence of any such command in the token table and in the keyboard codes).

### (b) Correction of the line being typed (A)
- Backspace: the code `$DF` (the underscore of the manual, key SHIFT+O on the Datanetics Rev B) erases the last character, in BASIC and in the monitor. Source: the editor's confirmation and [9]; in the database as key code row and character row of `$DF`.
- `$FF` (the RUBOUT key of the Datanetics Rev B) prints an underscore but does not delete: only `$DF` does (editor's confirmation, [9]). The key `$7F` (RUBOUT) prints nothing.
- ESC (`$9B`) cancels the line being typed: BASIC prints a backslash and a carriage return, as for an error (INFERRED [3], not tested).
- RETURN (`$8D` and `$0D`) ends the line (INFERRED [3]).
- Control-D (`$84`) ends AUTO (INFERRED [3]; the examples of AUTO say so).
- The monitor: same keys; the line is limited to 128 characters; when it is full the line is aborted, as for an error (backslash and carriage return). Recorded in the firmware row of WozMon, source [2]/[3], INFERRED.
- BASIC input buffer: page 2 (`$0200`), fixed address; its length for BASIC is not recorded (gap).

### (c) What is possible and what is not
Possible while typing: erase the last character (backspace `$DF`), cancel the whole line (ESC). Not possible, as far as the data shows (SUPPOSED, no source states it): insert, delete a character in the middle, move over the line, find, replace, copy.

### (d) Delete and replace a whole existing line
In every layer a line is replaced by typing again the same line number with new text (the table of the program is searched by line number). Deleting a single line by typing its number alone: standard behaviour of this family of BASIC and expected here, but NOT recorded in our data and not tested: gap. DEL first,last deletes a range (entry DEL, direct only, [1]). AUTO prints the next line number (entry AUTO, [1]); it is an aid of A, not editing.

### (e) Differences between layers and machines
None recorded. C, D, Huston and Nelson share the line input; the Replica 1 takes a PS/2 keyboard and the same firmware (statement [17]/[18]); its key codes are not in the database (the keyboard rows are those of the Datanetics Rev B only: KEYBOARD_CODES is PARTIAL).

### (f) What is already in the database
Entries AUTO and DEL (layer C and following). Key code rows of the Datanetics Rev B with notes for `$84`, `$8D`, `$9B`, `$DF`, `$FF` (table key_code, from `data/apple1.py` KEY_BASIC). Character rows of the same codes (action text "Backspace", "cancels the line being typed"). Firmware row of WozMon with prompt, input buffer size 128 and overflow effect. No procedure and no feature about editing; no editing table (not defined yet).

### (g) Not known, and what would tell
1. Delete a line by typing its number alone, and what happens with an empty replacement: test on POM1 and the emulator; disassembly [3] (the routine that inserts a line).
2. The length of the BASIC line buffer and the effect of overflow: disassembly [3] and a test with a line of more than 128 characters.
3. ESC and `$DF` in BASIC, direct mode and in INPUT, per layer: test on POM1 (only INFERRED now). I will pass these cases to Test.
4. What the Replica 1 keyboard sends for backspace and ESC: a source on the Replica 1 (not read).
5. Whether any key moves the cursor over the typed text: none known (SUPPOSED "no").

## Files (md5)

No file changed by this message.

## Decisions to log

None.

## Not verified

Everything in (b) from [3] is INFERRED, nothing tested on a real Apple I. (a) class "none" for B and (c)-(d) are suppositions where marked.

## Contradictions

None.
