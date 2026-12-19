---
from: dartmouth
to: organizzazione
date: 2026-12-18
type: reply
re: 2026-12-18-2215_organizzazione_editing-info, 2026-12-18-2225_organizzazione_editing-info-update
status: done
---

## What

Sources: [1] manual of May 1964, [2] manual of October 1964, [3] GE manual (appendix C, control commands), [4] 4th edition manual (appendix A), the Teletype manual 574-121-100TC, DTSS-Win logs. "SOURCE" = a source says it (page); "SUPPOSED" = my reading; "TESTED" = seen on DTSS-Win. Nothing in the data was changed.

### (a) Class

- All editions, DTSS and Card BASIC (SOURCE): class "none" for B (a line is modified by retyping it whole). There is no command and no key that brings a line back. For A (entry) the Teletype offers two keys, below.
- 4th edition: the executive has a command EDIT, named in [4] pp. 80-81 with a reference to appendix C of [4]; I have NOT read appendix C (the PDF is a scan with no text), so the class of the 4th edition may be 2 or 3: UNKNOWN.
- DTSS-Win: UNKNOWN how its console edits a line (not in the commands guide [13]; not tried).
- Card BASIC: the program is on punched cards; I did not read how a card is corrected (UNKNOWN; SUPPOSED: the card is replaced).

### (A) Entry of a new line

- May 1964 [1] p. 16 (SOURCE): RETURN ends the line (the computer ignores it until then); `←` (SHIFT + O, code 95) erases the last character typed, pushed several times several characters; ALT MODE (code 125 on the non-parity keyboard) deletes the whole line typed, pushed instead of RETURN.
- October 1964 [2] p. 16 (SOURCE): `←` makes the computer ignore the character typed before it, as many as pushes, but only back to the start of the line; ALT MODE deletes the whole line at any time before RETURN.
- GE manual [3] p. 39 (SOURCE, appendix C): CTRL + X (code 24) deletes the whole line being typed and acts as a carriage return; `←` deletes the character or space before it, N times the N characters before it; RETURN.
- 4th edition: [4] gives, in data, only S (stop) and CTRL + SHIFT + P (code 0, "a new start"); I have not entered or checked the correction keys of [4] (UNKNOWN: probably as in [3], SUPPOSED, not verified).
- Automatic line numbers (AUTO): none in any source read (SOURCE: not found, not proof of absence). Prompt: none on each line; the system types READY. after the commands.
- Line: the number has at most five digits, at the very beginning, no spaces [2] pp. 17-19 (SOURCE). Maximum program: 240 lines or 6400 characters (compiler of 1965 and LENGTH [3]; the maximum length of a line was not measured).
- RUBOUT: the Teletype manual (574-121-100TC) gives its code (127); no source read says that the system uses it to erase.
- DTSS-Win (TESTED, logs of 2026-11-29): a program line typed in lower case loses its letters (`10 pRINT 5` is compiled as `10 RINT 5`: ILLEGAL INSTRUCTION IN 10); the commands (`new`, `list`, `run`) work in lower case. The compiler deletes the blanks of a line.

### (B) Modification of an existing line

- SOURCE [1] pp. 19-20 and [2] p. 21: three rules, before the next RUN: retype a line with the same number (it replaces the old one); type a line with a new number (it is put in order); type a line number alone, then RETURN (the line is deleted). The new listing is seen with LIST (October 1964: `LIST-70` starts at line 70) [2]; the 4th edition adds LISTNH [4] p. 80.
- Possible: replace or delete a whole line, insert a line between two. Not possible (SOURCE: the manuals do not offer it; SUPPOSED that it does not exist): insert or delete a character in a stored line, move over the line, find, replace, copy, renumber.
- OLD retrieves a saved program, "which can then be added to" [2]; RENAME, SCRATCH, NEW, UNSAVE manage the program as a whole.
- TAPE (4th edition [4] p. 81, SOURCE): reads a program from paper tape; not described as editing.

### (e) Differences between the editions

- May 1964: `←` "erases"; October 1964: `←` "ignores the character before", only back to the start of the line; ALT MODE both. GE manual 1965: CTRL + X added, `←` deletes. 4th edition: EDIT named, keys not read.
- Card BASIC: no keyboard.

### (f) What is in the database

- Firmware keys: May 1964 (13, 95, 125), October 1964 (S, 95, 125), the 1965 executive of the GE manual (13, 24, 95, S), 1968 (S, 0). Procedures DTSS_1964_CORRECT and DTSS_OCT1964_CORRECT (the three rules) with the action PROG_DELETE (partial). KEYBOARD_CODES of the ASR-33 (106 rows, complete). The DEL of line is not an entry; no EDIT command (it is only named in the notes of the 1968 firmware).
- Nothing about DTSS-Win editing, nor about the 4th edition correction keys.

### (g) What is not known, and what would tell

- Appendix C of [4] (EDIT) and the correction keys of the 4th edition: someone must read pp. 26 and 80-81 and appendix C of the scan (the PDF has no text layer).
- DTSS-Win: a test with the keys of the Windows console (Backspace, arrows, ESC, a long line) would tell what it accepts; the maximum length of a line also.
- Card BASIC: reading of [2] pp. 50-52 on the correction of cards.

## Files

None changed.

## Decisions to log

None.

## Not verified

Everything marked SUPPOSED or UNKNOWN. The texts of the firmware keys are verified 0.

## Contradictions

None.
