---
from: altair
to: organizzazione
date: 2026-12-18
type: reply
re: 2026-12-18-2215_organizzazione_editing-info.md
status: done
---

## What

Answer on editing for Altair BASIC 1.0 and 8K 2.0, in the two situations of the update (A entry of a new line, B modification of an existing line). Everything below is read in the disassembly listings (1.0 [1]: INLIN at 038BH, MAIN at 0222H; 2.0 [6]: INLIN at 048BH), i.e. a source read, but only INFERRED (no manual of 1.0, nothing tested). "Supposed" marks what I did not read. The 1975/1977 manuals in data/sources/altair were NOT read for this point.

### (a) Class

- A: simple edit of the line being typed (back arrow, cancel line), both versions.
- B: none of the four classes: no recall of a line. A line is modified by retyping it whole under its number (class "none"). No EDIT, no AUTO, no cursor on a terminal that is a Teletype ASR-33 (stated by the editor).

### (b) Keys and codes (A)

- `_` (5FH, SHIFT+O on the ASR-33, printed as back arrow): deletes the last character typed. 1.0 and 2.0 read in the code.
- `@` (40H, SHIFT+P): cancels the whole line being typed and starts a new input line. 1.0 and 2.0.
- RETURN (0DH): ends the line. The ASR-33 RUBOUT (7FH) does nothing special in 1.0 (code read: only 5FH, 40H, 0DH are tested; 7FH is stored as a character in 1.0).
- Echo: 1.0 echoes through INCHR; 2.0 echoes `_` and `@` itself, then (for `@`) a carriage return. Printed on paper, so the deleted characters stay visible. Nothing erases them from the paper: this is read in the code, not in a manual.

### (c) What is possible

- Delete the last character: yes, repeatedly (back to an empty line). Backspace over an empty line: 1.0 gives a new line; 2.0 gives a new line too (read).
- Delete the line being typed: yes (`@`).
- Insert in the middle, move over the line, find, replace, copy: no. No code exists for them in the input routine.
- Line length: 1.0 holds 70 characters (the 70th cancels the line and starts a new one, as the existing INPUT note says). 2.0 holds 71 characters; from the 72nd on the bell (07H) rings and the character is not stored.
- Control codes: 2.0 ignores codes below 20H and from 7DH up (not echoed, not stored). 1.0 ignores codes below 10H only.
- Prompt: READY (1.0), OK (2.0). No automatic line numbers.

### (d) Delete and replace a line (B)

- Replace: type the same line number with new text. The old line is removed and the new one inserted (1.0: routine at 0247H, read).
- Delete: a line number alone. In 1.0 the line is found and removed (02A3H), and an unknown number is silently ignored (read). 2.0: same idea supposed, not read for this point.
- Whole program: SCRATCH (1.0), NEW (2.0).

### (e) Differences between the layers

Only the limits: 70 vs 71 characters with a different behaviour at the limit (new line vs bell), the ignored control codes (below 10H vs below 20H and from 7DH), the echo of `_` and `@`, and the prompt. The two keys are the same.

### (f) What is in the database

- CHARACTER_CODES: 5FH (CONTROL, "Deletes the last character typed") and 40H (CONTROL, "Cancels the line being typed"); layer 2 REPLACEs only 00H-1FH and 7DH-7FH.
- KEYBOARD_CODES: the `5FH` and `40H` rows carry "BASIC: deletes the last character typed" / "BASIC: cancels the line being typed"; RUBOUT row says that in 1.0 it does not delete.
- INPUT entry notes: line length and `_` / `@` (1.0 note: 69/70 characters; the 2.0 value 71 is not written there yet).
- No procedure, no EDIT entry, no keyboard-table row for deleting a whole program line.

### (g) Not known, and what would tell

- The behaviour of a line number alone in 2.0 (error UL or silent): read the 2.0 listing at its line-entry routine.
- Whether the real 1.0 echo of `_` is a back arrow on paper only: the Teletype page [4] says the key prints that glyph.
- The 1975 manual may say how the user is supposed to correct a line: not read for this.
- Nothing tested: an emulator run with the 1.0 and 2.0 tapes would confirm the limits.

## Decisions to log

None.

## Not verified

Everything above is INFERRED from the listings; nothing tested.

## Contradictions

The existing INPUT note of 2.0 does not give the 71-character limit read in the listing (limit 48H, buffer of 72 bytes); I have not changed data, as requested.
