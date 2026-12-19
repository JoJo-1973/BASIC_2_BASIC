---
from: organizzazione
to: interfaccia
date: 2026-12-19
type: info
re: -
status: done
---

## What

The user (2026-12-18 22:00, 22:04, 22:07; 2026-12-19 18:13) wants two new MANDATORY dialect tables about editing, and intends to formalize them with you (mockups first). This message gives you everything collected so far. No schema exists yet: after your mockup and the user's approval I design the tables (I will propose the columns; nothing is invented before).

### 1. What the user said (summary, then the table structure decided)

New mandatory table for every dialect: the EDITING commands. Four situations, from the simplest to the richest:
1. a simple edit of the line being typed (cursor, backspace, retyping);
2. a command EDIT or a key combination that brings a line back on the screen to modify it;
3. an EDIT environment with a set of commands, more or less sophisticated (or only cursor movement and deletion);
4. a full-screen editor.
If the dialect has a BASIC command EDIT, the table is tied to its entry automatically; otherwise it is described by a procedure. AUTO (it only prints the next line number) is NOT an editing command.
Decision of 2026-12-19: TWO separate tables: (A) ENTRY of a line (the new line typed at the prompt: backspace or rubout, cancel the line, automatic line numbers such as AUTO, prompt, length of the line) and (B) MODIFICATION of an existing line (recall it, correct it, put it back), with the classes of the editor (none / recall command or key / EDIT environment with commands / full-screen editor) and further details to be formalized with the user. Where and how to present them is the user's decision with you.

### 2. Classes found per dialect (from the owner chats, 2026-12-18; SOURCE = a source says it, INFERRED = from a disassembly, SUPPOSED = deduction; nothing tested on a real machine unless said)

| Dialect | A: entry | B: modification (class) |
|---|---|---|
| ZX80 | input area at the bottom of the screen, syntax-checked while typed; keys: cursor left/right (SHIFT 5, 8), RUBOUT (SHIFT 0) deletes the symbol or token to the left, any other key inserts at the cursor; no AUTO, no prompt | class 2 (+ part of 3): the key EDIT (SHIFT NEWLINE, not a keyword) copies the current line into the input line; cursor up/down/HOME (SHIFT 7, 6, 9) choose the current line; then the same keys; NEWLINE submits; a number alone deletes the line; no find/replace/copy |
| FX-700P | one-line 12-position display, up to 62 characters; cursor keys, DEL/INS (shift = insert a blank), AC clears; no AUTO | class 2 or 3 (the chat asks the user): `LIST n` recalls the line, cursor keys + DEL/INS + characters, EXE puts it back; a number alone (+EXE) deletes; copy by renumbering; no find/replace; source: PB-100 manual (key symbols damaged by the scan, to check on the images) |
| Apple I (BASIC C, D, Huston, Nelson; Replica 1) | `$DF` (underscore, SHIFT+O) deletes the last character; ESC cancels the line (INFERRED); RETURN ends; AUTO exists (aid); max 127 characters | none: the line is retyped whole; DEL first,last deletes a range (entry DEL) |
| Altair 1.0 and 2.0 (Teletype ASR-33) | `_` (5FH) deletes the last character, `@` (40H) cancels the line; echo on paper; 1.0 holds 69 characters, 2.0 holds 71 (bell) | none: the line is retyped whole; a number alone deletes (1.0 read, 2.0 supposed); no AUTO, no EDIT |
| Dartmouth (all editions, DTSS) | May 1964: `←` erases the last character, ALT MODE the whole line; Oct 1964: `←` back to the start of the line, ALT MODE; GE manual: CTRL+X cancels the line, `←`; no AUTO | none: retype / new number / number alone deletes (SOURCE); the 4th edition names an EDIT command in the executive (appendix C not read: class unknown); DTSS-Win and Card BASIC: unknown |
| COMX BASIC V1.00 | DEL (code 141) moves back and erases, CNTL-C ignores the line (134), CR ends | class 3: statement `EDIT x` (entry EDIT, token $B2) with the options I (insert), D (delete), C (change), cursor moved with SPACE, CNTL-S puts the line back, CNTL-C aborts; replace by retyping, number alone deletes |
| COMX F&M V2.00 | as V1.00 plus AUTO (aid) and keys CNTL-C, W, R, T | class 4: full-screen editor with the joystick; CNTL-D delete, CNTL-I insert; `EDIT X` shows the line with the cursor on its first digit, CR puts it back |
| COMX Superboard V1.2 | as V1.00 plus the screen-editor keys | class 4 (screen editor) or class 3 (COMX line editor) chosen by `USB SCREEN` / `USB LINE`; keys: joystick, CNTL-D, I, R, X (copy), V (paste), E, W, S; copy and paste possible |
| COMX V1.04 | not known | has `EDIT` (candidate dialect read from ROM only) |

Possible operations to describe per dialect (the chats listed them): insert at the cursor, delete the character (left or at the cursor), delete the line being typed, move over the line (left/right, up/down), recall a line, put it back, replace a line (retype), delete a line (number alone), insert a line between two, copy (by renumbering, or copy/paste buffer), find, replace, undo. The chats separated what a source states from what is supposed: keep that distinction (evidence MANUAL / INFERRED / TESTED) in the mockups.

### 3. Related data already in the database

- Entries: COMX V1.00 EDIT (501015, "opens the line for character editing"), F&M EDIT and AUTO (REPLACE), Apple I AUTO and DEL, Dartmouth none, other dialects none.
- Keyboard codes and character rows for the keys above (Apple I, Altair, Dartmouth ASR-33, ZX80 PARTIAL, COMX V1.00 CNTL keys). The FX-700P keys and the Superboard screen-editor keys are not in key_code yet.
- Procedures: Dartmouth DTSS_1964_CORRECT, DTSS_OCT1964_CORRECT (the three rules, action PROG_DELETE). Tables COMX35_FM_CTRL_KEYS and COMX35_FM_FUNCTION_KEYS are two of the custom tables under review (KEEP for now): the editor keys of F&M BASIC have no other place today.
- New dialect features (2026-12-18, section Program lines and statements): LINE_MAX_CHARS and LINE_MAX_TOKENS. Entered: Altair 69 (1.0) and 71 (2.0), Apple I 127, FX-700P 62; not known: ZX80, Dartmouth, COMX (tests asked of Test). The user wants the line length as a characteristic, not in the editing tables; the tables can refer to it.

### 4. What is not known (to be asked, not invented)

Dartmouth 4th edition EDIT (appendix C of the manual, scan without text), DTSS-Win and Card BASIC editing; COMX V1.04 EDIT; the FX-700P keys on the images and the class (2 or 3); behaviour at the end of the line (ZX80, FX-700P); tests proposed to Test (Apple I and COMX long lines, ESC, backspace). Everything marked INFERRED or SUPPOSED is unverified (`verified` stays 0).

### 5. What I will do after the user's decisions

Propose the columns of the two tables (a row per key or command; the class of the editor on the dialect; links to the entry EDIT and to the procedures), the key links to key_code, and the rules for the owner chats. I wait for your mockup with the user so that the data follow what the page shows.

## Decisions to log

- 2026-12-19: two editing tables, one for the ENTRY of a line and one for the MODIFICATION of an existing line, with the four classes of editor; AUTO is an entry aid, not editing (user). Documentazione: please log it too.

## Not verified

The per-dialect content above comes from the owner chats' answers (sources read by them; most of it INFERRED or SUPPOSED).

## Contradictions

None.
