---
from: fx700p
to: organizzazione
date: 2026-12-18
type: reply
re: 2026-12-18-2215_organizzazione_editing-info.md
status: done
---

## What
Answer on the editing of the FX-700P, A (entry of a line) and B (modification of an existing line). Nothing changed in the data. Source read for this: the text layer of the **PB-100 manual** [12] (page numbers are the printed ones). The scan of the FX-700P manual [1] was **not** re-read for this; PB-100 and PC-4 are the same BASIC and machine apart from the RAM (user, 2026-12-05), but the editing text of [1] and of the PC-4 manuals is not compared. The key names are from the manual's text layer, whose symbols are damaged by the scan: they must be checked on the images.

### (a) Class
- A, entry: the line is typed in the display (a one-line display of 12 positions).
- B, modification: class 2 by the definition of the request, with the edit of the line at character level. The line is recalled with the command `LIST n` (`LIST` alone shows the lines one at a time with the [[EXE]]... key), then the cursor keys, the DEL/INS key and the characters are used; a line is put back with [[EXE]]. There is no EDIT command and no editor environment (no find, replace, copy). Say if you want it as class 2 or as class 3 ("only cursor movement and deletion").

### (b) How a line is corrected (what the source says)
- Cursor keys ◄ ► move the cursor one character; held down they repeat; held more than 1 second the cursor moves fast (p. 7, p. 35).
- DEL/INS key: alone it deletes the character at the cursor, the ones on the right move left (p. 7, p. 18). With the shift ([[SHIFT]]) it opens one blank space for the insertion (p. 7, p. 19).
- Correction (overwrite): move the cursor to the character and press the right one (p. 18).
- [[AC]] clears the whole display, so the line being typed too (p. 7, p. 20).
- Recall: `LIST n` shows line n; the cursor goes under the line; after the change [[EXE]] puts the line back (p. 35, 37). If [[EXE]] is not pressed only the display changes, not the written program (p. 35, 37). After [[EXE]] the next line is displayed in the same "change condition"; [[AC]] ends it (p. 35, 37).
- The line can be moved or copied by changing its number: recall it with `LIST n`, move the cursor under the digits of the line number, type the new number and press [[EXE]]: the line exists with the new number and the old one stays (p. 39).

### (c) What is possible
Source says possible: overwrite, delete one character, insert one character, move over the line with the cursor keys, delete the whole line by its number, add a line between two others by choosing a number, copy a line by renumbering it, correct a line while it is typed or after recalling it.
Source says nothing, so not known: find, replace, delete from the cursor to the end, jump to the start or the end of the line, go back to the previous line (only the next line is shown; the manual shows no key for the previous one).

### (d) Delete or replace a line as a whole
- Delete: type the line number alone and press [[EXE]] (p. 38).
- Replace: type the line again with the same number and [[EXE]]; the new line replaces the old one (p. 35, 36). Written to the manual's example: line 35 between 30 and 40 (p. 36).
- Line numbers can be chosen freely; the manual advises steps of 10 so that lines can be added later (p. 31, line numbers 1-9999 in the database).

### A. Entry of a new line
- Up to 62 characters are accepted in the display; the blinking cursor shows until 55 characters, then a blinking "|" from the 56th (p. 10).
- Correction while typing: as in (b) with the cursor keys and DEL/INS, before [[EXE]] (p. 18, 20).
- No automatic line numbers (AUTO), no prompt, no rubout key: not found in the manual text.
- A syntax error is shown after [[EXE]]; [[AC]] clears the message (p. 7).

### (e) Differences between layers
None known. The PB-100 manual is the only text read for this; FX-700P [1] and PC-4 [13] not compared.

### (f) What is in the database
- Entries: LIST (the command that recalls a line) with its form and the key; no entry for editing, no `procedure` rows for the FX-700P (0 rows).
- `KEYBOARD_CODES`: TO_DO for the dialect (KEY gives the character of the key; the codes of the cursor, DEL/INS, [[EXE]] and [[AC]] are not known).
- Abbreviation table with [[SHIFT]] and [[F]]; no key table of the editing keys.

### (g) Not known, and what would tell
- Names and symbols of the keys (INS/DEL as one key, the cursor symbols): the images of the FX-700P manual [1] (printed p. 7), to check.
- Whether DEL/INS has a repeat, what happens at the end of the line (62 characters), whether the previous line can be recalled, and what happens to a line longer than the display: only a real FX-700P, a PB-100 or a PC-4 would tell (PokecomGO2 is a simulator, no evidence).
- Whether the PC-4 manuals say anything different: the text layer can be read when you want it.

## Decisions to log
None.

## Not verified
Everything above is from the PB-100 manual [12] only, with its damaged key symbols. Nothing is tested on a machine.
