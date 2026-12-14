---
owner: chat "Altair"
scope: Altair BASIC in the database (machine ALTAIR_8800, dialects 1.0 and 8K 2.0); not the later versions (3.x-5.0, DOS, disk BASIC), which are not entered yet
status: draft
last_review: 2026-12-11
cap: 15 KB
---

# Altair BASIC

## 1. State

- Machine `ALTAIR_8800` (MITS, Intel 8080); two dialects, both on medium TAPE: `ALTAIR_BASIC_1_0` (layer `ALTAIR_BASIC_1_0_core`, id 400001) and `ALTAIR_BASIC_2_0_8K` (layers core + `ALTAIR_BASIC_2_0_8K_layer`, id 400002, kind LAYER). The dialect table has 2 rows for this system.
- Entered, all from disassemblies: 1.0 has 43 keywords, 40 entries, 13 errors, 10 memory pointers, 27 features; the 2.0 layer has 68 keywords, 18 errors, 8 features of its own, 55 entries in the layer (ADD, REPLACE or REMOVE), 64 entries in the dialect, and 54 + 40 examples (a REPLACEd entry has its own examples).
- Not entered: 4K 2.0 (no tape exists), 3.x, 4.x, 5.0, Extended and Disk BASIC, Altair DOS.
- `data/altair.sql` on disk (2026-12-06 09:48) matches `data/altair.py` (md5 032653e16bcf4cf6b38ea28e1e257df2); the database and the site are rebuilt by the editor, not by this chat.
- Evidence is INFERRED and `verified` = 0 on every row: no emulator test has been made.

## 2. Live decisions

- **Family and layers.** One family: 1.0 is the CORE layer; 2.0 is a layer on top with ADD / REPLACE / REMOVE (every 1.0 keyword REPLACEd for its new token, SCRATCH REMOVEd; OC, FN and NP errors REMOVEd). Later versions follow the same pattern.
- **Perimeter.** Only versions that show a real evolution of the language enter; the 2SIO tape of 1.0 is not a dialect (it differs in 24 bytes of console I/O and is a variant made by the archive's curator).
- **Public and local.** In the public repository only the two memory maps of `data/sources/altair/` are published (whitelist in `.gitignore`, GitHub/SQL, 2026-12-06); the tapes, the manuals, the notes and the `.lst` listings stay local. The listings are reproducible from the tapes with `tools/8080/`. A new file of this folder stays local unless its name is on the whitelist: ask `github-sql` to add it. Long passages of manuals are not copied into the maps.
- **Texts.** A key to press is written `[[KEY]]`, one key cap per key (`[[CTRL]] + [[C]]`); what the computer answers is written `{{READY}}`; what the user types is in backticks (G7, G10, G11).
- **Source rows.** The two tape images have author and year (G13): "Micro-Soft (software); image and readme by the archive's curator (name not stated)" and "Micro-Soft (software); tape image provided by Dave Williams", year 1975 = the year of the software; the dates of the image files are TO VERIFY.
- **Sources.** Only the disassemblies of the tapes in `data/sources/altair/`, plus the 1.0 readme. The 1975 manual in the same folder describes later versions (OK, NEW) and is not used for 1.0. Nothing from Gemini.
- **Console.** The Altair has no video: input and output go through a Teletype ASR-33 on a serial board (statement of the editor, 2026-11-29). `video_kind` = TELEPRINTER, `video_graphics` = TEXT_ONLY, `video_provided` = EXPANSION; sound and peripherals are NULL until a source is read. GLYPHS, SCREEN_CODES, COLORS and FIRMWARE_COMMANDS are NOT_APPLICABLE.
- **Character and key codes.** CHARACTER_CODES (128 rows) and KEYBOARD_CODES (106 rows, the ASR-33 non-parity keyboard copied from `data/dartmouth.py`) are COMPLETE. `character_code.kind` follows the code: back arrow `5FH` (deletes the last character) and `@` `40H` (cancels the line) are CONTROL, CR and LF are CONTROL, `5EH` stays PRINTABLE (it is the power operator), `60H`-`7EH` are UNUSED. The 2.0 layer REPLACEs only `00H`-`1FH` and `7DH`-`7FH`; `5FH` and `40H` are inherited.
- **Hardware modules.** `ALTAIR_88_SIO` ("MITS 88-SIO Serial Interface Board") and `ALTAIR_88_2SIO` ("MITS 88-2SIO Dual Serial Interface Board"; kind CARD, connection BUS "S-100 bus", evidence INFERRED) exist because they change the console I/O, not the language: no layer. Names are in Title Case (M20) and the descriptions only describe the board: no ports, bit values or addresses (M16). Peripherals, memory boards, cassette and disk boards are added with the versions that use them. Dialect rows are never renamed without warning the chat "Tassonomia".
- **Block structures (2026-12-13).** `FOR_NEXT` and `GOSUB_RETURN` in 1.0, written again with REPLACE in 2.0; `GOSUB_RETURN` has two alternative OPEN entries in 2.0 (`GOSUB`, `ON...GOSUB`). `ON...GOTO` (1.0, REPLACE in 2.0) and `ON...GOSUB` (ADD in 2.0) are separate entries; 1.0 has no `ON...GOSUB`.
- **Entry names (2026-12-13).** No manual page titles exist (disassemblies only), so every multi-keyword name is the keywords of the full syntax in order: `FOR...TO...STEP`, `IF...THEN` (the 2.0 alternative `GOTO` is in the syntax), `ON...GOTO`, `ON...GOSUB`, `DEF FN`. All rest on the syntax only.
- **Site data rules (2026-12-13).** `usage_mode` is BOTH except INPUT and DEF FN of 2.0 (PROGRAM, ID error in direct mode); the Altair has no per-statement check in 1.0 (da verificare for INPUT). Parameter names and descriptions follow the formulaic table; operator operands are `left`/`right`/`operand`. Notes are about BASIC (addresses stay in the memory maps). Example captions are the title or the specific sentence of the generator; examples without `form` belong to the only form. Block structure descriptions are the fixed sentences. The one-line `DEF FN` has no closing keyword, so it has no block structure (as in Dartmouth); reported to Organizzazione.
- **Parameter names (2026-12-14).** Names and descriptions follow `docs/schema/formulaic-parameters.md`. Free names with a specific description where the meaning differs: `left`/`right` of the relation in the 1.0 IF...THEN, `text` of the 1.0 PRINT, `port`, `mask`, `invert`, `count` of NULL, `argument` of FRE, POS and USR (USR has no address: the jump is patched).
- **String terminator (2026-12-14).** `STRING_TERMINATOR`: 1.0 "Not applicable" (no string variables), 2.0 "None" (a 4-byte descriptor holds the length), from the memory map [8]; `verified` = 0. Every function and operator form has a return type except the relational signs of 1.0, which exist only in IF (TRUE_VALUE and FALSE_VALUE are "None" there).
- **Returned value and references (2026-12-14).** The relational signs of 1.0 have `returns_value` = 0 (valid only inside IF). Notes of features and tables that name the listing carry `[1]` (1.0) or `[6]` (2.0): the source numbers of the id block.
- **Operators and types (checked in the code, `verified` = 0).** `RELATIONAL_COMPOUND` = sequence of the single tokens; `RELATIONAL_REVERSED` = Yes (any order, any number of characters, blanks allowed: CHRGET skips them; `<=>` is always true). `DEFAULT_NUMERIC_TYPE` = Floating point, `TYPE_DECLARATION` = None (no DEFxxx), `MIXED_NUMERIC_MODES` = Not applicable. No `&H` or `&O` constants in either version: no `parameter_kind_base_mark` row and no note.
- **Actions.** The five actions added to the catalogue are linked: OUT -> IO_PORT_OUT, INP -> IO_PORT_IN, WAIT -> IO_PORT_WAIT, NULL -> IO_PADDING, FRE -> MEM_FREE.
- **Examples.** Every entry has at least one example. No manual of 1.0 exists, so all are written by Claude from the disassembly (`verified` 0, no `source_id`, not run); they show the quirks read in the code.

## 3. Open questions

- Announcement date of 1.0: the online readme says March 1975, the local copy says April 1975. The database says April. Blocked by: no primary source read. Who: the editor.
- Which revision of the 88-SIO each setting of bit 6 of the front-panel switches matches at 2.0 cold start. Blocked by: the code does not say; needs the board documentation or a test.
- Whether `FNA` and the numeric variable `A` share a slot in 2.0 (the `ORI 80H` at 0C42H seems to be lost). Blocked by: needs an emulator test.
- Glyphs: the Tassonomia decision of 2026-11-28 (no glyph tables for machines without video) is under review; until it is settled the screen code of a printable row is its ASCII code and GLYPHS stays NOT_APPLICABLE.
- Year of the machine: not stated by the sources read.
- The LINE_NUMBERS rule inherited from the 1.0 error rule says "above 32759", while the 2.0 limit is 65529. Whether the rule needs its own REPLACE row in the layer is to be decided.
- Emulator: none has been installed. Candidates for the test backend: z80pack `altairsim` (8080, 88-SIO, 88-DCDD) and SIMH AltairZ80 (2SIO console, disks, `expect`/`send`); the 88-SIO setup in AltairZ80 is not verified. Not needed before the disk versions.
- Whether 1.0 and 2.0 are nodes of the tree is for the chat "Tassonomia" (note sent on 2026-11-29).

## 4. Analyses and sources

| File | What it contains | State |
|---|---|---|
| `data/sources/altair/BASIC Ver 1-0.tap` | 27 NUL + sync byte + 4480-byte raw dump at 0000H (patched for 88-SIO rev 1) | current |
| `data/sources/altair/BASIC Ver 1-0 for 2SIO.tap` | same tape; 24 bytes differ (ports 10H/11H, active-high status, 6850 init at 113AH) | current |
| `data/sources/altair/BASIC_Ver_1-0.lst` | 8080 disassembly of 1.0 (md5 d2d2c3c2e78f9573379ce22a0a741b11), made by `tools/8080/mklst.py` | current |
| `data/sources/altair/BASIC_Ver_1-0_memory_map.md` | layout, pointers, number format, errors with raising addresses, stack frames, language features, 2SIO differences (md5 03a3325b9ee54d042e6c246bb428aad4) | current |
| `data/sources/altair/8K BASIC Ver 2-0.tap` | MITS checksum format, 26 records, all checksums OK, image 0000H-1947H, not a snapshot | current |
| `data/sources/altair/BASIC_8K_Ver_2-0.lst` | disassembly of 2.0 (md5 92edac935a1f895957f2b2e7e253589a), made by `tools/8080/mklst20.py` | current |
| `data/sources/altair/BASIC_8K_Ver_2-0_memory_map.md` | same content as the 1.0 map, for 2.0 (md5 b2e652d33d18a5e3a656eee802f7643f) | current |
| `tools/8080/` | `dis8080.py` (decoder), `mklst.py`, `mklst20.py`, `header.txt`, `header20.txt`; the listings are reproducible | current |
| `data/sources/altair/*.pdf` | manuals 1975, 1977 (4.0, 4.1) and notes on later versions; not used for 1.0 or 2.0 | to read when the later versions are entered |

Facts worth knowing before touching the data:

- 1.0: 43 keywords with token 80H + 2 * index; prompt READY; floating point = signed exponent byte + 24-bit two's complement mantissa (not MBF); no strings; one-dimensional arrays; FOR frame of 18 bytes (marker 82H) and GOSUB frame of 6 bytes (marker 98H) on the 8080 stack; sentinel at STREND; `:` separates statements; REM ends at the colon; a false IF skips only to the colon; `-2^2` = 4.
- 2.0 (8K): token 80H + index; prompt OK; exponent in excess 80H; strings with 4-byte descriptors and a string space set at cold start; multi-dimensional arrays; DEF FN; FOR marker 81H and GOSUB marker 8CH; FOR restarts an open loop on the same variable; NEXT closes inner loops; RETURN discards open FOR loops; `-2^2` = -4; relational operators give -1 or 0.

## 5. Data and generators

- `data/altair.py` generates `data/altair.sql`; id block 400000 (`ID`); the generic layer generator is `gen_layer` with the specs `L1` and `L2` (`LAYER_SPECS`, `DIALECTS`). The machine, sources, modules and layers come first, then the dialects.
- Source ids: 400001-400005 (1.0 listing, tape, memory map, Teletype page, Teletype keyboard manual) and 400006-400008 (2.0 listing, tape, memory map).
- `table_status` (1.0): CONTROL_STRUCTURES PARTIAL, MUSICAL_NOTES NOT_APPLICABLE, the others COMPLETE; the 2.0 layer keeps CONTROL_STRUCTURES PARTIAL.
- Tests: no suite for the system yet. The chat "Test e verifica esempi" owns the procedure (`tests/PROCEDURE.md`, `tools/testsuite/`); a delivery note was sent to it. A backend needs an 8080 emulator (see the open questions).
- A change to the generator is checked by building a copy of the schema, `base.sql` and the generated SQL outside the project folder (foreign keys and integrity OK); the editor runs `rebuild_all.py`.
