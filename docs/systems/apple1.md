---
owner: chat "Apple I"
scope: Apple I BASIC (Apple-1 and Replica 1): state of the data, live decisions, open questions, sources and generators. Not the schema (docs/schema/) and not the test procedure (tests/PROCEDURE.md).
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# Apple I BASIC

The hardware side (WozMon and ACI firmware commands, keyboard, character codes, glyphs, machine page) is in `apple1-hardware.md`. Counts of firmware and keyboard data: 8 firmware command rows (WozMon 5 rows, ACI 3 rows), 7 procedures, 176 `key_code` rows, 256 character codes, glyphs and screen codes for both machines.

## 1. State

- Four dialects, all in `data/apple1.py` (ids from 300001): all named *Apple I BASIC* with the version C [core C], D [C, D], D (Huston Version) [C, D, Huston], D (Nelson's Patch) [C, D, Nelson] (codes APPLE1_BASIC_C, _D, _HUSTON, _NELSON). Huston and Nelson both branch from D. The lineage links the nodes by code. Versions A and B (W. Sander) have no known copy: lineage nodes only.
- Machines: Apple-1 (default medium TAPE, hosts all four dialects) and Replica 1 (Nelson's patch only).
- Entries (checked in the database built on 2026-12-06): core C 57 (46 documented + 11 undocumented tokens; 9 with `implemented = 0`), D 15 (6 REMOVE), Huston 6, Nelson 7. Examples: 76 (C), 11 (D), 7 (Huston), 7 (Nelson); every entry has an action and at least one example. Features 25, errors per entry 46 rows. Keyword tokens: 105 rows in C and 20 in D (70 with a context). Unused slots of the syntax table ($02, $21, $2B, $2C, $41, $4A-$4C, $73, $75-$77) have no entry; $74 is an internal marker written by INPUT.
- Control structures (2 rows: FOR, GOSUB) and memory pointers (11 rows) are in the core layer; `table_status` CONTROL_STRUCTURES, PROGRAM_LAYOUT and VARIABLE_LAYOUT are COMPLETE.
- Evidence: nothing is tested on a real Apple I. Results come from the 6502 emulator of `tools/6502/` (INFERRED) and, for the cases of `tests/apple1/tests.json`, from POM1 (Dec 2026). `verified` = 1 only on 8 features and 22 entry errors (21 in C, 1 in D) that passing POM1 cases cover completely; every example, procedure and other flag is 0.
- Last build checked: temporary copy of 2026-12-06; the real database has not been rebuilt since the changes of 28/11 to 6/12 (the user runs `rebuild_all.py`).

## 2. Live decisions

- **BASIC image names.** Names of the images in `data/sources/apple1/images/` (local, third-party ROM content, not published): `apple1_C.bin`, `_D`, `_H`, `_N`, built by `tools/6502/apple1_images.py` from the listings. The Pagetable image is D plus Nelson's patch, not a C; the C disassembly is complete (the file name "incomplete" means only: no PEEK/POKE). *(to log)*
- **NO END.** The message table holds "NO END" in every version. C prints `*** NO END ERR` (offset $31), D, Huston and Nelson print `*** END ERR` (offset $34, as the manual says). In the database `NO_END` is `NO END ERR` in layer C and REPLACEd by `END ERR` in D. *(to log)*
- **Entry names.** The names with several keywords follow the manual [1] where it gives the statement: `FOR...TO...STEP` (p. 11), `IF...THEN` (p. 12), `HIMEM=` and `LOMEM=` (p. 10, printed `HIMEM = (expr)`). `HLIN...AT` and `VLIN...AT` rest on the syntax table only (the manual does not document them). All other statements have one keyword.
- **Parameter names.** They follow `docs/schema/formulaic-parameters.md` (`first`/`last`, `line`, `variable`/`expression`, `address`, `left`/`right`/`operand`, `string`, `length`/`size` of DIM). Free names stay where the meaning differs: `TAB expr` (a number of spaces, not a column), `AUTO val1, val2`, `PLOT x,y`, `HLIN x1,x2 AT y`, `VLIN y1,y2 AT x`, the substring `m`, `n`. The names of the manual are in `original_syntax`.
- **Entering the monitor.** The procedure `APPLE1_CALL_MONITOR` (`CALL -256` from BASIC invokes WozMon, action `SYS_MONITOR`) holds in every version of the BASIC. The only source is the editor's statement of 2026-12-14 (source [18]); `verified` = 1 because the editor tested it on POM1 (no report in `tests/apple1/pom1/` yet). `REPLICA1_CALL_MONITOR` is the same for the Replica 1 (editor's statement; `verified` = 1 by the editor).
- **Context tokens.** A keyword has one token per context (`=` 5, `(` 7, `,` 15, PRINT 3); in layer D the keywords `,`, `TO`, `AT` are REPLACEd to carry their full D token set. A syntax node whose token depends on the next item (PRINT, `;`, `,`, INPUT, DIM) leaves `token_id` NULL.
- **Entries that do nothing.** Keywords with a token but no useful effect are entries with `implemented = 0`: OFF, COLOR=, PLOT, HLIN...AT, VLIN...AT, VTAB, USR, INPX (RNDX in D), COLOR; HIMEM and LOMEM as functions work in C only (1 there, 0 from D). Their forms carry the action `SYS_NO_EFFECT` (id 210; note = what the version does), USR carries `MEM_CALL` (PARTIAL, it crashes), `^` carries `OP_POWER` (PARTIAL in C, it crashes; works in Huston), the HIMEM and LOMEM functions of C carry `MEM_GET_HIMEM` / `MEM_GET_LOMEM` (211, 212). A form's note names no version; a layer that behaves differently redefines the entry (no row of `form_action_note` is needed except OFF in Huston). VLIN, VTAB and INPX are REMOVEd in D. Effects are INFERRED (emulator) and noted in description and notes.
- **RAM-dependent results.** In D and Huston `PRINT HIMEM` reads RAM above $0FFF: 0 in our emulator (zeroed RAM), -1 on POM1. In Huston PLOT has no range check and PLOT and OFF depend on zero-page contents (nothing with zeroed RAM; `*** >32767 ERR` on POM1). The data say "depends on the memory"; the emulator keeps zeroed RAM and the three test cases are observations.
- **Memory structures.** FOR frames: 10 bytes x 8 at $0120-$016F (ten 8-byte arrays, low bytes then high bytes), count in $FB; GOSUB frames: 4 bytes x 8 at $0100-$011F, count in $FC. Zero-page pointers: LOMEM $4A, HIMEM $4C, RND $4E, PP $CA (program start, grows down from HIMEM), PV $CC, PLINE $DC, PVERB $E0, input buffer $0200. FOR limit is read once, the body runs at least once, the variable holds the first value past the limit after the loop, NEXT of an outer loop closes the inner one, FOR on an open variable opens a nested loop (more than 8 FORs gives `>8 FORS`). DIM ERR only when the variable exists and is not the last created.
- **Types and operators.** One numeric type (16-bit integer, -32767..32767), no type declaration, mixed modes not applicable (verified = 0). `<=`, `>=`, `<>` are one token each; `=<`, `=>`, `><` are rejected (SYNTAX ERR); a space between the two characters of `<=`, `>=`, `<>` is accepted (emulator, all four versions).
- **Errors.** Rules NUM_LITERAL→GT_32767, NUM_ARRAY_ELEMENT→RANGE, ACTION STR_SUBSTRING→STRING; per-entry rows for GOTO, GOSUB, RETURN, FOR, NEXT, END, IF...THEN, RUN, LIST, DEL, AUTO, LOMEM=, DIM, LET, INPUT, COLOR=, PLOT, HLIN, VLIN, `/`, MOD, RND, `( )`, POKE. TOO LONG: 17 nested parentheses accepted in C (18 fails), 13 in D, Huston and Nelson (14 fails). Limits of HLIN and VLIN differ per version (C checks the arguments, D is erratic, Huston crashes, Nelson checks nothing).
- **Verified.** Only the user sets `verified`. It is set on what passing POM1 cases cover in every version where the item is visible; where a case covers part of a row's claim the row stays 0. The list is `_VERIFIED_FEATURES_POM1` and `_VERIFIED_ERRORS_POM1` in `data/apple1.py`.
- **Tests.** The suites are owned by the chat "Test e verifica esempi" (`tests/PROCEDURE.md`); this chat sends requests and does not write runners. the examples are this chat's.

## 3. Open questions

- Every INFERRED fact still needs a check on a real Apple I or an independent emulator (MAME, a Replica 1); POM1 covers the cases of `tests.json` only, not the examples. Blocked by access to the machine; the user decides.
- The manual differs from the code on a string not dimensioned (0 characters against 1), padding with blanks, the DIM error (RANGE against >255) and TOO LONG / TOO MANY PARENS; which message the site shows first is for the site chat.
- `HLIN 1,10 AT 5` in Nelson: the program that follows does not return to the prompt in the POM1 transcript, and once (in a batch) POM1 printed `*** SD CARD OS 1.3` with I/O errors; not reproduced alone. Cause unknown; blocks: no source.
- Not tested: the range of the program line numbers, whether the loop variable can be changed, the rounding of a negative quotient, RND with a negative argument, the range of the line numbers of DEL and AUTO, the limits of VTAB, USR and INPUT, MEM FULL when variables are created.
- The checksum program at $0300-$035F mentioned with the Huston copy is not in the image; the author of the working `^` is not stated. The attribution of the patch to Larry Nelson rests on C. Howell's thread: check against Nelson's letters; check on the Replica 1 that the same image is used (display port $D012).
- The manual PDF and the disassemblies are in `data/sources/apple1/`.

## 4. Analyses and sources

- `data/sources/apple1/apple1_basic_manual.pdf`: Preliminary Apple BASIC Users Manual (scanned; printed page = PDF page - 2). MANUAL source [1]; the emulator and analysis of `tools/6502/` are [8].
- `data/sources/apple1/apple.applei.1976.102646518.pdf`: Apple-1 hardware manual with the WozMon listing [2] (video output, 40 x 24; nothing in it produces sound).
- `data/sources/apple1/01_a1_basic_c_incomplete.asm`, `02_a1_basic_c_pagetable.asm`, `03_a1_basic_c_briel.asm`, `04_a1_basic_d.asm`, `05_a1_basic_d_huston.asm`, `06_a1_basic_pom1.asm`, `a1basic.s`: disassemblies of the versions; 01 (C) is complete, 02 is D + Nelson, 05 is Huston, 06 is the image bundled with POM1. Current.
- `data/sources/apple1/apple1-rom.txt` (WozMon listing), `acidisassemble1-4.jpg` (ACI, read by eye), `MM5740AAE.xlsx` (keyboard encoder ROM), `apple1_charset.png` (POM1 screenshot), `apple1_2513_cm2140.png` (chip datasheet page): sources of the firmware, keyboard and glyph data. Current.
- `tools/6502/`: `emu6502.py`, `apple1.py` (machine wrapper), `asm6502.py`, `apple1_images.py` (builds the four images), `pom1_tcp.py` (runs the paste files through the POM1 Terminal Card), the suite runs with `tools/testsuite/suite.py apple1`. Owner for the suite files: chat "Test e verifica esempi".
- `tests/apple1/`: `tests.json` (83 cases, 258 runs on C, D, H, N), `README.md`, `pom1/` (export files, transcripts `*_out/`, reports `{C,D,H,N}_report.md`). POM1 run of 1-4 December 2026: every case passes except UND2, UND3 and ERR11H, which are observations (RAM-dependent results).
- The earlier analysis documents were deleted (29/11/2026); their content is in the database and in the taxonomy tree.

## 5. Data and generators

- `data/apple1.py` writes `data/apple1.sql` (loaded by `build_database.py` with the other `data/*.sql`). Id block 300001-399999 (`docs/rules/id-blocks.md`). Layers C (core), D, Huston, Nelson; an entry of a layer replaces the inherited one of the same name and category; examples and per-entry errors of a layer replace the inherited ones of the entry; an entry removed by a layer loses the inherited examples. Test copy: copy `data/`, `schema.sql` and `build_database.py` to a temporary folder, run `python3 data/apple1.py`, `python3 build_database.py --file <db>`, then `pragma foreign_key_check`.
- Actions added for Apple I in `data/base.sql`: PROG_DELETE 199, PROG_AUTO 200, MEM_SET_HIMEM 201, MEM_SET_LOMEM 202, OP_MOD 203, OP_POS 204 (others: SYS_NO_EFFECT 210, MEM_GET_HIMEM 211, MEM_GET_LOMEM 212 by the database chat).
- Taxonomy: the nodes are in `taxonomy/` and `data/sources/lineage/` (chat "Tassonomia"); this chat sends change requests.
- Tests that cover the system: `tests/apple1/tests.json` through `tools/testsuite/suite.py apple1` (`--tests`, `--examples`, `--export`, `--compare`).
- **Line numbers.** Parameter kind `LINE_NUMBER` (literal, `is_line_number` 1, limits 0-32767: the largest number the tests accepted, `>32767 ERR` above it) for LIST, DEL, RUN, IF...THEN and the first AUTO value; stored in two bytes, little endian (INFERRED [8]). Not tested: the reading of a line number as an integer literal, larger numbers; no Long type.
- **Line length.** `LINE_MAX_CHARS` = 127 characters (layer C, inherited by D, Huston, Nelson): the input routine at $E280-$E2AF stores into $0200,Y and cancels the line when the index reaches $80 (INFERRED [3], same routine in the six listings, not tested; line number counted). `LINE_MAX_TOKENS` is left without a value: no source gives it.
- **Editing.** One configuration LINE_ENTRY, class NONE (the line is retyped whole): rows backspace `$DF`, ESC, RETURN (INFERRED [3]), AUTO (p. 9), DEL (p. 10), and the unverified "line number alone + RETURN". WozMon and ACI keys stay in `firmware_input_key`.
