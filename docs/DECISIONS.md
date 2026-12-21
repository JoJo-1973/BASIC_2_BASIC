---
owner: chat "Documentazione"
scope: newest decisions (one line each) and the index of the decision files by topic; the older decisions are in docs/decisions/
status: stable
last_review: 2026-12-12
cap: 40 KB (append-only log)
---

# Decision log

Format, one line each, newest at the bottom:

`D-NNNN | YYYY-MM-DD | chat | summary (<= 200 characters) | link or "-"`

Codes are never reused. A superseded decision moves to `docs/archive/DECISIONS_superseded_*.md` with the decision that replaces it. **Newer decisions win**: the ones below are newer than every decision in `docs/decisions/`.

New decisions are appended here. When this file passes 12 KB, Documentazione moves the oldest ones to the topic file they belong to (nothing is dropped).

## Decisions by topic: read the file of your topic besides this one

| File | Topic | Decisions |
|---|---|---|
| `docs/decisions/process.md` | Process: documentation, files, repository, ids and chats | 47 |
| `docs/decisions/schema.md` | Schema and database: tables, vocabularies, glyphs and Unicode | 19 |
| `docs/decisions/schema-entries-and-types.md` | Schema: actions, entries, firmware, types (newer decisions) | 28 |
| `docs/decisions/site-panels.md` | Site: dialect page panels and keys (D-0230 and later) | 33 |
| `docs/decisions/schema-editing-characters.md` | Schema: editing, operators, characters, markets (D-0240 and later) | 24 |
| `docs/decisions/site.md` | Site: design, machine page, style rules | 36 |
| `docs/decisions/site-entry-page.md` | Site: entry page (rules A7 to A22 and later) | 27 |
| `docs/decisions/systems.md` | Systems: decisions and facts of each machine and dialect | 50 |
| `docs/decisions/taxonomy.md` | Taxonomy and lineage | 7 |
| `docs/decisions/tests.md` | Tests and verification | 23 |

## Newest decisions





D-0317 | 2026-12-21 | Test | COMX-35 box tests of the 80-column board start it with CARD S4; every line typed afterwards has 32 leading spaces because Emma loses keys after a CR (TESTED; cause not found) | tests/PROCEDURE.md

D-0318 | 2026-12-21 | user | class Warning: messages that are not errors (the program is not stopped): error.severity ERROR or WARNING; behaviour ONCE, REPEATS or ESCALATES (to error N if not solved); BREAK is an ordinary error; trappable becomes 1, 0 or NULL (NULL = the dialect has no trapping mechanism) | docs/site/style-dialect-panels.md
D-0319 | 2026-12-21 | user | the last four custom tables of the COMX-35 leave the database: COMX35_EXPBOX_CARD_FUNCTIONS (already in the firmware commands and accesses of the thermal and printer cards, no migration), COMX35_FM_CTRL_KEYS (rows of the F&M editor configuration), COMX35_FM_FUNCTION_KEYS (key_code rows, CNTL + letter), COMX35_PRINTER_MESSAGES (warnings of the printer card); ROM addresses of the messages are dropped | docs/site/machine-page.md
D-0320 | 2026-12-21 | user | messages raised by a statement of a COMX card become errors of the layer of the card: NO-SUCH-COMMAND (printer), WRONG SELECT CODE (thermal printer), STARTING ADDR = OR > ENDING ADDR (memory dump); the failure strings of the memory test, copy and modify programs (HI-FAIL, LO-FAIL, WRITE FAIL AT, CHANGE FAIL: M=) stay in the descriptions of the commands | docs/site/style-dialect-panels.md
D-0321 | 2026-12-21 | user | errors and warnings printed by a firmware (monitor, executive, card ROM) are recorded in a table of the firmware with the structure of the error table (not in the errors of a dialect layer) and shown in the firmware section of the machine page after Commands; the errors of the dialect stay the errors of the language; the decisions D-0318 (warnings, trappable) and D-0320 (errors of the COMX cards) apply to that table | docs/site/machine-page.md
D-0322 | 2026-12-21 | user | Superboard (COMX-35) USB firmware: 13 messages become errors of the firmware table (A); the string variable in front of a USB command is its trapping mechanism (the message goes into the string and the program goes on): trappable = 1 for the 12 messages of the commands that accept it, INVALID PARAMETER of USB AIBO X escapes it (trappable = 0) | docs/site/style-dialect-panels.md
D-0323 | 2026-12-21 | user | USB card V1.0 (COMX-35): 6 messages (INVALID DIRECTORY, COULD NOT CREATE DIRECTORY, COULD NOT DELETE DIRECTORY, COULD NOT DELETE FILE, NO SUPER BOX FOUND, INVALID RAM BANK) become errors of the firmware table with trappable and the moment of the message to verify (the notes go when Test settles them); once a firmware error is in the table, the sentences of the command descriptions that list the message are removed (G15: the table speaks for itself) | docs/STYLE_SITE.md
D-0324 | 2026-12-21 | user | where a message sits (refines D-0321): the errors of a statement that a layer adds to the language stay in the layer (the 6 errors of the COMX-35 expansion box: CARD and DOS); the messages of programs and routines with no statement of their own (monitors, executives, card routines reached with CALL) go in the firmware table; the Superboard refusal of CARD B15 is recorded as an error of the firmware with the message to read (da verificare) | docs/site/style-dialect-panels.md
D-0325 | 2026-12-21 | user | COMX-35 80-column card keyboard: keyword mode ([[CNTL]] + [[F]], flag $41DF) is a modal plane: its keys are rows of key_code in the 80-column layer with plane_state KEYWORD_MODE (one row per word; keys always active without state; CNTL+Q and CNTL+T with two rows: action when the mode is off, word when on); the keyboard-codes panel shows the planes and the Typed as column says the mode; the feature MODAL_KEYBOARD is Yes with the card; conflict with the F&M function keys on CNTL+F/Q/T to verify | docs/schema/character-model.md
D-0326 | 2026-12-21 | Organizzazione | errors of a firmware are rows of error with firmware_id (alternative to layer_id, exactly one), not a second table, so a warning can escalate to a firmware error | docs/schema/levels-and-dialects.md
D-0327 | 2026-12-21 | user | new chat Emulatori (slug emulatori) owns tools/emulators/ (shared CPU/device framework; one evaluation card per machine, internal vs external emulator, in the system dossier); internal-emulator results are INFERRED and only decide which cases the user runs on the reference emulator (TESTED); reference emulators stay Emma, POM1, DTSS-Win, EightyOne, a second one joins only by user decision; third-party binaries, ROMs and sources are not put in the public repository | tools/emulators/
D-0328 | 2026-12-21 | user | third-party emulators are installed by the user in tools/emulators/external/<name>/ and test binaries (ZEXDOC, 6502 functional test, 1802 test ROMs) in external/_testbins/; the folder is never in the repository (.gitignore by GitHub/SQL) and the documentation tools skip it | tools/emulators/
D-0329 | 2026-12-21 | user | the shared emulator framework lives in tools/emulators/ (core/, cpu/, devices/, machines/), owner chat Emulatori; existing internal emulators (tools/1802, z80, 6502, gecos, 8080) stay with their owners until retrofit, with an import shim at the old path | docs/systems/emulators.md
D-0330 | 2026-12-21 | user | a result of an internal emulator, or of an external one that is not the machine's reference, is INFERRED and decides which cases the user runs on the reference emulator; a CPU or device is accepted only when it reproduces a reference trace or a standard CPU test | docs/systems/emulators.md
D-0331 | 2026-12-21 | user | the engine for the bulk tests of a machine (internal or external scriptable emulator) is chosen machine by machine with a five-criteria evaluation card kept in docs/systems/emulators.md section 2; framework phase F0 done, F1 (COMX-35 core on the 1802 emulator, acceptance on trace3.log and trace4.log) next | docs/systems/emulators.md
D-0332 | 2026-12-21 | interfaccia | Errors panel of the dialect: second table "Warnings" (Message, Behaviour once/repeats/becomes error N, Meaning, Raised by, Layer), trappable NULL is not "cannot be trapped"; entry page: second list "Warnings" after the errors (A11); test check_errors_panel extended (A37) | docs/site/style-dialect-panels.md
D-0333 | 2026-12-21 | interfaccia | machine page: sub-section Errors of a firmware (after Commands, only when the firmware has errors or warnings): same tables as the dialect panel without Layer, Raised by = commands of the firmware; rule M25, test check_firmware_errors; the test M3 and the G15 audit accept it | docs/site/style-machine-page.md
D-0334 | 2026-12-21 | user | no dialect of the project has a trapping mechanism (INFERRED from the statement lists, not tested): trappable is NULL on every layer error; owners migrated (D-0318) | data/*.py
D-0335 | 2026-12-21 | Dartmouth | Dartmouth errors have trappable NULL in every edition; TOO_MUCH_INPUT of the 4th edition is a WARNING (ONCE); the three messages of the 1965 executive (WHAT?, NO_HELLO, ILLEGAL_USER_NUMBER) are firmware errors of firmware 200003 | data/dartmouth.py
D-0336 | 2026-12-21 | Apple I | RETYPE LINE (version D) is a WARNING, REPEATS (owner's reading of the manual, to confirm) | data/apple1.py
D-0337 | 2026-12-21 | COMX-35 | the Superboard manual table SB Error Messages (69 messages, numbers kept) is filed as firmware errors of firmware 530002; no custom table of the COMX-35 is left | data/comx35_zzzzzzfwerrors.py
D-0338 | 2026-12-21 | user | data/sources/MANUALS.md is the local inventory of manuals, datasheets and service notes for every chat (generated by tools/docs_manuals.py, never published); chats read the documents of a system and its chips before testing, writing an emulator or importing a system | PROJECT.md
D-0339 | 2026-12-21 | Organizzazione | data_type.variable_use (SCALAR_AND_INDEXED, SCALAR_ONLY, NONE) declares that a type has no arrays (ZX80/Apple I strings, FX-700P $) or no variables at all (Dartmouth LONG); the gap view lists only what the declaration does not explain; view v_data_type_variable_problem must be empty | docs/schema/parameter-types-and-returns.md
D-0340 | 2026-12-21 | Dartmouth | the messages SUBSCRIPT ERROR, DIMENSION ERROR and SYSTEM ERROR keep the word ERROR in the stored text (the ROM prints it; DTSS-Win TESTED) | data/dartmouth.py
D-0341 | 2026-12-21 | user | test A37: the final " ERROR" of a message is a decoration (data gap) only where most of the messages of the dialect have it; where a few have it (Dartmouth SUBSCRIPT ERROR, DIMENSION ERROR, SYSTEM ERROR) it is part of the text printed by the ROM and is not reported | docs/site/style-dialect-panels.md
D-0342 | 2026-12-21 | user | Variable types panel: under the table one sentence per data_type.variable_use that is not SCALAR_AND_INDEXED ("No arrays of String." / "No variables of type Long."); no new column in Data types | docs/site/style-dialect-page.md
D-0343 | 2026-12-21 | user | the custom tables (custom_table, custom_column, custom_row, custom_cell: generic grids) are removed from the schema: every table has a typed target; one-off data go in typed tables | schema.sql
D-0344 | 2026-12-21 | user | Character codes panel: popup of the glyph (fields only when present, action once per mode), table Control codes grouped by code like Variable types, no palette menu (default palette of the set), PAL/NTSC: full-height glyph with the rows hidden by NTSC dimmed and one note under the table | docs/site/style-dialect-panels.md
D-0345 | 2026-12-21 | user | popups of the Screen codes: Glyph, Effect, Attributes (code_attribute: CELL for printable codes, FOLLOWING for screen codes interpreted by the hardware), Printed by (primary character code outside the parentheses, from screen_code.primary_character_code, never the lowest by default); the dimmed rows of a glyph come from charset_display, not from a fixed 8 | docs/site/style-dialect-panels.md
D-0346 | 2026-12-21 | user | Screen codes: table Special codes (screen codes interpreted by the hardware) under the first grid of each machine, same form as Control codes, columns Code, Effect, Printed by + optional Mode, Set, Attributes, Notes; the repeated notes of the screen codes (COMX-35 bits 7 and 6, Apple-1 "Same glyph as") leave the rows: a table note, or the popup data | docs/site/style-dialect-panels.md
