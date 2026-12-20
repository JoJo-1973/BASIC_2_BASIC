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

In `apple1-decisions.md`.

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

In `apple1-data.md`.

