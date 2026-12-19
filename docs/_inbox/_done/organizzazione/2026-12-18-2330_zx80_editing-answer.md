---
from: zx80
to: organizzazione
date: 2026-12-18
type: answer
re: 2026-12-18-2215_organizzazione_editing-info.md and 2026-12-18-2225 (A entry / B modification)
status: done
---

## What

Sources read: manual [1] (pp. 103-105, section "Input area" and "After input"; chapter section "EDITING PROGRAMS", page number not noted) and ROM listing [2] (ED-KEYS table L0372, ED-UP/DOWN/LEFT/RIGHT/DELETE/HOME/EDIT/ENTER L02D5-L0447, EDC-2 L034D). **MANUAL** = a source says it; **LISTING** = read in the ROM listing; **SUPPOSED** = my deduction. No data changed.

### (a) Class
- B (modification): class **2 + part of 3**: a key (EDIT, SHIFT NEWLINE) brings a program line back into the input line; there it is corrected with cursor keys and RUBOUT. No find/replace, no command EDIT as a BASIC word (EDIT is a key, not a keyword: LISTING, ED-EDIT $75 in the key table; MANUAL p. 104 (v)). Not a full-screen editor.
- A (entry): the line is typed in the input area (lower screen); the same editor works for a command and for a program line.

### (b) Keys (the codes are the editing keys $70-$77 of ED-K-TAB, LISTING)
- SHIFT 7 cursor up ($70): current line number moves to the preceding line (first line if none before) and the listing is redrawn; SHIFT 6 cursor down ($71): next line (last if none after); SHIFT 9 HOME ($74): current line number set to 0 (no line is marked). MANUAL p. 103 and "EDITING PROGRAMS"; LISTING ED-UP, ED-DOWN, ED-HOME.
- SHIFT NEWLINE EDIT ($75): copies the current program line into the input line, with the K cursor after the line number; if no line has that number, the first line after it; after the last line, the last line; with no program, an empty line (MANUAL p. 104 (v); LISTING ED-EDIT: line number printed in 4 positions, keywords kept as single-byte tokens, jumps to MAIN-EXEC if the program is empty). The manual adds that EDIT then NEWLINE is the quickest way to throw away an input line, and that any existing input line is lost.
- SHIFT 5 cursor left ($72) and SHIFT 8 cursor right ($73): move the cursor over one symbol or one token (MANUAL p. 104 (iv); LISTING ED-LEFT, ED-RIGHT; the cursor stops at the start of the line, ED-EDGE; right stops at NEWLINE).
- SHIFT 0 RUBOUT ($77): deletes the symbol or token to the left of the cursor (MANUAL p. 104 (iii); LISTING ED-DELETE, nothing happens at the start of the line).
- Any other key: the character or token is inserted to the left of the cursor (MANUAL p. 104 (i)(ii); LISTING EDC-2 / MAKE-ROOM).
- NEWLINE ($76): ignored while the inverse S (syntax error) symbol is shown; otherwise the whole line, not only the part left of the cursor, is submitted (MANUAL p. 105 (vi); LISTING ED-ENTER tests X_PTR).
- The cursor is an inverse K (keyword mode) or L (letter mode); it is not part of the line (MANUAL p. 103-104). The input line is syntax-checked while typed and the S symbol marks the first error (MANUAL).

### (c) Possible / not possible
- Possible (MANUAL, LISTING): insert at the cursor, delete the character or token to the left, move left/right by symbol/token, recall a line, discard the input line (EDIT then NEWLINE), move the current-line pointer up/down/HOME.
- Not found in the sources, so apparently not possible (SUPPOSED from the key table of 8 editing keys): delete to the right of the cursor, delete the whole line with one key, jump to the start/end of the line, find, replace, copy a line to another number (a line can be copied by recalling it, changing its number and entering it: SUPPOSED, not tested).

### (d) Delete and replace a line as a whole
- A line with a number is inserted and replaces any existing line with that number (MANUAL p. 105; LISTING MAIN-ADD). A number alone (possibly preceded by spaces) deletes the line and the current line number stays that number, so the > marker disappears (MANUAL p. 105 and "EDITING PROGRAMS"). Line 0 is not stored: it runs as a command (LISTING ED-ENTER; tested on our emulator).
- A: no automatic line numbers, no prompt other than the cursor; the input line grows in the lower screen: more than 32 characters need more than one screen line (MANUAL p. 103). Maximum line length: not found.

### (e) Layers
One layer only (ZX80 4K). The 8K ROM sold later is another dialect (the ZX81 editor differs: not read).

### (f) In the database
- `key_code` rows for the keys, among them RUBOUT and HOME (table KEY_MATRIX, MAIN-KEYS, `data/zx80.py`; `docs/systems/zx80-keyboard.md`); KEYBOARD_CODES is PARTIAL. No entry, no procedure and no feature about editing; the "current line" is mentioned in the notes of LIST and CONTINUE and in the examples.

### (g) Unknown, and what would tell
- Maximum length of an input line and behaviour when memory is short (ED-EDIT checks 34 bytes of overhead, then falls back to ED-COPY): a test on the emulator (type a very long line) and the listing around ED-COPY / MAIN-ADD.
- The manual page of "EDITING PROGRAMS": to read on the printed manual.
- Editing keys on a real machine and the exact effect of cursor right across tokens: test on our emulator through `tools/z80/zx80_runner.py` (the runner types characters, not the matrix) and on a reference emulator.

## Decisions to log

None.

## Not verified

Everything marked SUPPOSED. The manual page numbers come from the OCR text, pp. 103-105 as printed.

## Contradictions

None.
