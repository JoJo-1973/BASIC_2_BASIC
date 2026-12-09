---
owner: chat "COMX-35"
scope: COMX-35 and its derivatives (core BASIC V1.00, expansion box, DOS, printer cards, 80-column board, F&M BASIC V2.00, Superboard V1.2): state, live rules, open questions, analyses, generators; not the content of the analyses
status: draft
last_review: 2026-12-06
cap: 15 KB
---

# COMX-35 (and derivatives)

## 1. State

Test build of 2026-12-06 (`python3 build_database.py --file /tmp/dostest.db`): `integrity_check` ok, `foreign_key_check` empty.

- Machine `COMX35` (RCA CDP1802, video CDP1869/CDP1870). Dialects (4): `COMX35_BASIC_V100` (500001), `COMX35_BASIC_V100_EXPBOX` (570001), `COMX35_FM_BASIC_V200` (590001), `COMX35_SUPERBOARD_BASIC` (550001, name `COMX-35 Superboard BASIC`, version `SB BASIC ROM, FW build 200`). DOS, printer and 80 columns are layers only, never dialects.
- Layers (7): core 500001, DOS 550001, Superboard 550002, 80 columns 560001, box 570001, printer 580001, F&M 590001.
- Stacks: box family = core + box (required) + DOS, printer, 80 columns (optional). Superboard = core + Superboard layer (required) + DOS, printer, 80 columns (optional); there is no box layer because the box firmware (the `CARD` handler) is part of the card ROM. DOS, printer and 80 columns `REQUIRES` the box layer in `layer_relation`; on the Superboard the Superboard layer meets that requirement.
- Hardware modules: 11 in the COMX block (520001-520011; the table has 13 rows because 2 belong to Altair). Firmware with own ROM: 8 rows (530001 thermal card, 530002 Superboard V1.2, 540001-540006 cards, 540006 being the disk controller card). `firmware_command` rows in the COMX range: 184 (112 USB statements of the Superboard, 551001-551112, plus 4 Superboard bank/slot commands). `firmware_access`: 183 rows (152 RUNS, 18 NOT_ASSIGNED, 13 ERROR), 42 aliases in `v_firmware_alias`.
- Character sets: 5 (40-column V1.00 base, V1.01-V1.03 and V1.04 as differences, 80-column board v1.0 and v1.1). `v_glyph_unicode_todo` is empty for them. Examples written by Claude have `verified` = 0; nothing of the COMX is covered by `tools/testsuite` yet.
- Open questions in the database: 22 unresolved, 14 resolved (all in the COMX layers).

## 2. Live decisions

- Primary source order: ROM bytes > manual page images > OCR text > emma02 pages (secondary). Evidence is MANUAL / TESTED (only after the user runs it) / INFERRED (read from ROM). Where no source says it, the entry is TO VERIFY. Gemini material is not a source.
- `character_code.kind` follows what the ROM does: codes 10 and 13 are controls (LF and CR, comparison in the print routine at `$0258`), not the manual's graphic symbols. Code `$86` in the 40-column output is cursor left (TESTED), in the 80-column layer it is delete, as a keyboard name Control-C.
- Reaching a card ROM: `CARD` is box firmware (`$E817`); `CARD Pm` = `CALL (@C040,m-1)` for the printer card (m >= 1); the CALL handler is at `$2C00`. These aliases are `firmware_access` rows (`via` CARD / CALL / CALL_SELECT), not custom tables. The USB statements of the Superboard are `firmware_command` rows without `firmware_access` (they are dispatched by the `USB` token, not by CARD or CALL). `firmware.kind` = `CARD_ROM` for card ROMs.
- Superboard V1.2: ROM banks 0-7 (MAIN, ERR, HELP, DISK, MON, TENN, DMON, SPAC; slot code = bank x 32 + `$10`) and RAM banks 8-14. Its BASIC (16 KB) derives from the V1.01-V1.03 family (closest `comx35.1.1.bin`), 1,928 bytes differ (INFERRED).
- DOS (ROM `fdc.bin`, card id 3): 52 directory entries, 6 open files, error 133 is "file name not yet opened" (the "already open" case is 129). Errors are raised with `CALL $1076` plus the code byte. The ROM calls the handler (`CALL $B700`) with routine numbers 0-33 and 36; codes 128-136 are error codes. The parser accepts `@` followed by exactly four hexadecimal digits (otherwise error 120).
- Video chip: bit 0 of the OUT 5 command (low byte, `$41C3`) is the character-memory access mode (CDP1869 data sheet, OCR); the 8/9 lines per character bit is bit 3. F&M V3.2 leaves the access mode set after the call, V3.1 does not.
- Taxonomy stays with the chat "Tassonomia"; the Superboard is node 25 of the tree ("Superboard BASIC"), COMX V1.01-V1.03 and F&M V3.10/V3.20 are ROM variants, not nodes.
- Id blocks: see `docs/rules/id-blocks.md`. `syntax_node` ids start at `(block + 150000) * 10`, except `zzcards` and `zzusb` at `(block + 300000) * 10`.
- Keyboard codes of the Superboard screen editor are the codes the keyboard sends: CNTL-R is `$8C` and CNTL-S is `$87` (manual A.2), the other CNTL keys are letter - 64. Texts follow `docs/STYLE_SITE.md`: keys to press in `[[...]]`, typed commands in backticks.
- The chat never rebuilds the real database or the site; it runs only test builds.

## 3. Open questions

Details are in the table `open_question` (layers 500001-590001); the real blockers:

- **R8 at `CALL (@C040)`.** The handler at `$2C00` loads R8/RA only for 2- and 3-argument forms, so with no argument R8 keeps its previous value. An emulator run would settle it; the CPU emulator `tools/1802/emu1802.py` has no keyboard input path and the typed keys never reach `$2C00`. Blocked on a working tokenised-input path. Who: COMX chat.
- **DOS parser forms and READ with addresses (questions 1 and 5).** The routines at `$B600/$B700` (handler, table at `$B72C`) are RAM and are in neither `fdc.bin` (8 KB at `$C000`) nor the BOOT block of the disk images. A dump of the card RAM, or a DOS ROM that includes it, is needed. Who: the user.
- **Printer cards.** Thermal entries `$C100/$C103/$C106` (to `$C1D7/$C2BB/$C12E`) and serial entries (`$C216/$C1CA/$C20F`) are not traced, so they are unnamed. Serial card: banner `V1.00` against the manual's `V2.00` cannot be tied; the manual's 200 baud is a misprint (code table 110, 300, 600, 1200). Memory-copy example `CALL (@C10C, 12FF, 52FF)`: which number is source or target.
- **F&M BASIC V2.00.** Image offset below `$5D74` (above it the run-time table address + `$8D` is the image address); how the new words are stored; handlers of READY, LIST, DEFUS, COLOR, EDIT; syntax of JOY1, JOY2, TYP; error numbers 79/80 against the printer card's use of 80; the author's name cut by padding; whether TEXT (X) sets the colour for input and output; which machine and ROM V2.00 needs. V3 vocabulary is not compared with V2.00.
- **Box.** Does the box ROM change more of `$1600-$17FF` than the one difference seen; BANK entry `$EA5D` (manual) against `$EA6D` (dispatch of `$E817`); slot pin-out text (OCR unreliable) not entered.
- **80 columns.** How CNTL-Q and CNTL-T reach the output routine while CARD hooks are installed; how the BASIC reads `DOSCAT` typed without the space.
- **Superboard.** `CARD B` without a number has no access row (the schema asks for a parameter with CARD); the error code of `CARD B15`; the behaviour of `CARD S0` (manual only); the entries of the language (expressions as arguments, text errors) are not written; the 112 USB statements have no examples.
- **Core.** The flag bytes `$4298` and `$429D` were 0 in every dump (the ROM sets `$4298` to `$FF` at `$054D`); which BASIC hooks use the driver entries `$C100/$C103/$C106`; how `CHARACTER` uses R8.

## 4. Analyses and sources

All in `data/sources/comx35/` unless stated; owner is the COMX chat; state as checked on 2026-12-06.

Current (kept as sources):
- `COMX_BASIC_V1.00_analysis.md`, `_dispatch_and_video.md`, `_errors_by_statement.md`, `_handlers.csv`: core BASIC (tokens, dispatch, video, errors per statement).
- `COMX_card_api_analysis.md`: how BASIC reaches a card ROM (CARD, CALL), printer entry tables, the four verified points.
- `COMX_Superboard_firmware_analysis.md`, `COMX_Superboard_notes.md`, `COMX_SB_usb_command_table.csv`: Superboard (firmware images, banks, USB table of 112 records; manual notes).
- `COMX_rs232_FM_printer_FM_expansion_identification.md`: serial card, F&M printer card, F&M expansion V3.1/V3.2, video command word.
- `COMX_FM_BASIC_analysis.md`, `COMX_FH_BASIC_notes.md` (not rechecked on 2026-12-06): F&M BASIC V2.00.
- `COMX_DOS_commands_analysis.md`: DOS manual, disk format, ROM findings.
- `COMX_expansion_box_analysis.md`, `COMX_printer_interface_analysis.md`, `COMX_thermal_printer_card_analysis.md`, `COMX_80col_analysis.md`, `COMX_PL80_service_manual_notes.md`: boxes, cards, 80-column board, PL-80 plotter.
- `COMX_charsets.md` and `COMX_charset_*.csv`: character sets of the ROMs.
- `COMX_CTONE_test_results.md`, `COMX_memory_tests_results.md`, test `.bas` files and key files: tests run in Emma by the user.
- `COMX_risposta_a_documentazione.md`: reply of the chat to the Documentazione chat of 2026-12-06 (archived on 2026-12-06 in `docs/archive/comx35/`).

Draft: `COMX_BASIC_V1.00_syntax_draft.md` (December draft: the syntax in the database is the one that counts).

To update: `COMX_rom_images_inventory.md` (missing thermal, `usb_super`, Usb FW images), `COMX_new_manuals_inventory.md`, `COMX_web_sources_notes.md`.

Executed (archived on 2026-12-06 in `docs/archive/comx35/`, user's decision): `COMX_rollout_plan.md`, `COMX_database_insertion_plan.md`, `COMX_palette_schema_proposal.md`.

Requests (archived on 2026-12-06 in `docs/archive/comx35/`): `COMX_request_to_organizzazione_2..5.md` (palettes, DEFxxx and variable types, base-mark constants, missing actions; absorbed in `schema.sql`, `data/base.sql` and `docs/schema/`, confirmed by Organizzazione) and `COMX_request_to_interfaccia_web.md` (absorbed by the site, confirmed by Interfaccia web). EOP and EOD are not missing: their forms are linked to the actions MEM_PROGRAM_END and MEM_DATA_END.

Outside the folder: ROM and disk images in `Emma_02/data/Comx` (not in the repository), manuals as PDF in `data/sources/comx35/`, character set tables of the Unicode work in `data/sources/unicode/x-comx35-40col.txt`, `x-comx35-80col-v1.0.txt`, `x-comx35-80col-v1.1.txt`.

## 5. Data and generators

- Generators in `data/`, loaded in alphabetical order: `comx35.py` (core, keywords, errors, character sets), `comx35_80col.py`, `comx35_dos.py`, `comx35_expbox.py`, `comx35_firmware.py`, `comx35_fm.py`, `comx35_printer.py`, `comx35_zmodules.py` (modules and the box family), `comx35_zzcards.py` (CARD/CALL variants and the Superboard bank/slot commands), `comx35_zzusb.py` (112 USB statements, Superboard layer and dialect). Each writes its own `.sql`.
- Id blocks: core 500000-519999; 520000 modules, 530000 firmware, 540000 cards, 550000 DOS and USB/Superboard (shared, no id twice in one table), 560000 80 columns, 570000 box, 580000 printer, 590000 F&M (`docs/rules/id-blocks.md`).
- Unicode of the glyphs: `comx35.py` reads `x-comx35-40col.txt` (sets 301-303), `x-comx35-80col-v1.0.txt` (304) and `x-comx35-80col-v1.1.txt` (305) through `tools/unicode/unicode_tables.py`, and sets `inverse_of` for the 80-column codes `$80-$FF` whose bitmap is the exact complement of `$00-$7F` (123 glyphs in v1.0, 8 in v1.1; 34 of the v1.0 inverses are inverses of blanks and carry U+2588). The 17 glyphs of the 40-column set with no Unicode have a private-use code point (`unicode_pua`).
- Tools: `tools/1802/` (`dis1802.py` disassembler, `emu1802.py` CPU only, `comx35_tokenise.py` tokeniser, `handlers1802.py`).
- Checks: test build only; `foreign_key_check` and `integrity_check` are empty/ok on the 2026-12-06 build.
