---
owner: chat "Altair"
scope: Altair BASIC in the database (machine ALTAIR_8800, dialects 1.0 and 8K 2.0); not the later versions (3.x-5.0, DOS, disk BASIC), which are not entered yet
status: draft
last_review: 2026-12-14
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
- **Actions.** The five actions added to the catalogue are linked: OUT -> IO_PORT_OUT, INP -> IO_PORT_IN, WAIT -> IO_PORT_WAIT, NULL -> IO_PADDING, FRE -> MEM_FREE.
- **Examples.** Every entry has at least one example. No manual of 1.0 exists, so all are written by Claude from the disassembly (`verified` 0, no `source_id`, not run); they show the quirks read in the code.

## 3. Open questions

- Announcement date of 1.0: the online readme says March 1975, the local copy says April 1975. The database says April. Blocked by: no primary source read. Who: the editor.
- Which revision of the 88-SIO each setting of bit 6 of the front-panel switches matches at 2.0 cold start. Blocked by: the code does not say; needs the board documentation or a test.
- Whether `FNA` and the numeric variable `A` share a slot in 2.0 (the `ORI 80H` at 0C42H seems to be lost). Blocked by: needs an emulator test.
- Glyphs: the Tassonomia decision of 2026-11-28 (no glyph tables for machines without video) is under review; until it is settled the screen code of a printable row is its ASCII code and GLYPHS stays NOT_APPLICABLE.
- Year of the machine: not stated by the sources read.
- The LINE_NUMBERS rule inherited from the 1.0 error rule says "above 32759", while the 2.0 limit is 65529. Whether the rule needs its own REPLACE row in the layer is to be decided.
- Emulator (D-0451): Open SIMH (AltairZ80) is the reference emulator of the Altair dialects. The chat `emulatori` built `altairz80` in the workspace (source in tools/emulators/external/Open-SIMH, scripts in tools/emulators/simh/, results in docs/systems/emulators-results-external.md): images 1.0 (two variants) and 8K 2.0 run with identical logs on repeated runs; paper-tape load PARTIAL. The binary is not in the repository; on Windows the route is `simh_wsl.bat` (not run there yet). Versions without an image (3.2, 4.0, 4.1, 5.0, Timesharing, ROM BASIC) are not covered. Nothing of Altair is TESTED yet.
- CONDITION parameter kind (user, 2026-12-19): added only if a test shows that `PRINT 1>0` gives an error; otherwise not. In 1.0 the listing says the relational signs work only inside IF [1]; 2.0 gives -1 or 0 [6]. Blocked by: needs an emulator test.
- Whether 1.0 and 2.0 are nodes of the tree is for the chat "Tassonomia" (note sent on 2026-11-29).

## 4. Analyses and sources

- Tapes, disassemblies, memory maps and tools, with the facts of 1.0 and 2.0 to know before touching the data: [altair-sources.md](altair-sources.md).
- Rules applied to the data (block structures, entry names, parameters, errors, returned values, types): [altair-data-rules.md](altair-data-rules.md).

## 5. Data and generators

- `data/altair.py` generates `data/altair.sql`; id block 400000 (`ID`); the generic layer generator is `gen_layer` with the specs `L1` and `L2` (`LAYER_SPECS`, `DIALECTS`). The machine, sources, modules and layers come first, then the dialects.
- Source ids: 400001-400005 (1.0 listing, tape, memory map, Teletype page, Teletype keyboard manual) and 400006-400008 (2.0 listing, tape, memory map).
- `table_status` (1.0): CONTROL_STRUCTURES PARTIAL, MUSICAL_NOTES NOT_APPLICABLE, the others COMPLETE; the 2.0 layer keeps CONTROL_STRUCTURES PARTIAL.
- Tests: no suite for the system yet. The chat "Test e verifica esempi" owns the procedure (`tests/PROCEDURE.md`, `tools/testsuite/`); a delivery note was sent to it. A backend needs an 8080 emulator (see the open questions).
- A change to the generator is checked by building a copy of the schema, `base.sql` and the generated SQL outside the project folder (foreign keys and integrity OK); the editor runs `rebuild_all.py`.
