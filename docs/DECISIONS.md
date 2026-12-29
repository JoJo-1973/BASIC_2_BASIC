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
| `docs/decisions/process.md` | Process: documentation, files, repository, ids and chats | 51 |
| `docs/decisions/schema.md` | Schema and database: tables, vocabularies, glyphs and Unicode | 19 |
| `docs/decisions/schema-entries-and-types.md` | Schema: actions, entries, firmware, types (newer decisions) | 28 |
| `docs/decisions/site-panels.md` | Site: dialect page panels and keys (D-0230 to D-0289) | 20 |
| `docs/decisions/schema-editing-characters.md` | Schema: editing, operators, characters, markets (D-0240 and later) | 23 |
| `docs/decisions/schema-editing-characters-2.md` | Schema: characters, glyphs, keyboards, errors, newer (D-0316 and later) | 23 |
| `docs/decisions/site.md` | Site: design, machine page, style rules | 36 |
| `docs/decisions/site-panels-2.md` | Site: dialect page panels and keys, newer (D-0290 and later) | 31 |
| `docs/decisions/schema-editing-characters-3.md` | Schema: characters, glyphs, Unicode and character sets, newer (D-0358 and later) | 24 |
| `docs/decisions/rights.md` | Rights, licences and third-party material (D-0378 and later) | 8 |
| `docs/decisions/schema-editing-characters-4.md` | Schema: characters, names of codes, ASR-33, newer (D-0398 and later) | 10 |
| `docs/decisions/evidence-and-review.md` | Evidence, verified, Rule T and review of entries (D-0417 and later) | 11 |
| `docs/decisions/schema-features-and-sources.md` | Schema 2026-12-27: feature lists, keys, parties, page and location, evidence, control names, sources, SIMH (D-0432 to D-0452) | 20 |
| `docs/decisions/site-entry-page.md` | Site: entry page (rules A7 to A22 and later) | 27 |
| `docs/decisions/systems.md` | Systems: decisions and facts of each machine and dialect | 36 |
| `docs/decisions/systems-2.md` | Systems: newer decisions (D-0160 and later) | 32 |
| `docs/decisions/taxonomy.md` | Taxonomy and lineage | 7 |
| `docs/decisions/tests.md` | Tests and verification | 24 |

## Newest decisions






D-0453 | 2026-12-27 | user | a TESTED fact wins over the manual: COMX-35 codes 129 and 131 take the names of the tested action (Cursor right, Cursor left); the manual A.2 has them swapped | [control-codes](schema/control-codes.md)
D-0454 | 2026-12-27 | user | each version of the ASR-33 uses the names of the standard of its time (ASA X3.4-1963, USAS X3.4-1968); keycap legends are not code names | [control-codes](schema/control-codes.md)
D-0455 | 2026-12-27 | user | ZX80 cursor codes: name = arrow, full_name = Cursor + direction | [control-codes](schema/control-codes.md)
D-0456 | 2026-12-27 | user | Altair 03H/0FH: key chords are not code names (supersedes the 2026-12-24 names; superseded by D-0458) | [control-codes](schema/control-codes.md)
D-0457 | 2026-12-27 | user | control name fallbacks set: Apple I, Altair and the five Dartmouth layers ASCII_ABBREVIATION; COMX-35 and ZX80 NONE | [control-codes](schema/control-codes.md)
D-0458 | 2026-12-27 | user | a key chord (CTRL + C) is the official name of a control code when a source writes it as such (Altair CTRL + C, CTRL + O; Apple I CTRL + D); supersedes the earlier "a chord is not a name" (D-0456) | [character-model](schema/character-model.md)
D-0459 | 2026-12-27 | Interfaccia/Organizzazione | free texts carry no evidence word or source name (columns evidence, source, page, location say it) | [extraction-checklist](rules/extraction-checklist.md)
D-0460 | 2026-12-27 | user | the source of a row goes in a table, not in the free text: `fact_source` (table_name, row_id, source_id, page, location, notes; several per row) for the tables with `evidence` and no source columns; free texts carry no source name or section; MANUAL rows need at least one source; views v_fact_source_problem, v_fact_source_gap, v_page_location_problem | [fixed-tables](schema/fixed-tables.md)
D-0461 | 2026-12-27 | user | one system for the source of a fact: `fact_source` for every table with evidence; composite-key tables named by `row_key` (key columns joined by '/', row_id NULL), no key change; old source columns and `entry_source` deprecated and copied by the build (copy file removed 2026-12-28, D-0470); replaces D-0460 where it differs | [fixed-tables](schema/fixed-tables.md)
D-0462 | 2026-12-27 | user | final form of a reference in a free text: callout [N] + locator from closed lists (p./pp., ch. sec. App. Tab. Fig. Pt. Sh. Col. Fn. Ex. Ln., @ $HEX; parts joined by '; '), after the full stop, no source name or section in words; checked by tools/refs.py | [source-references](schema/source-references.md)
D-0463 | 2026-12-27 | user | the build derives `fact_source` rows from the canonical `[N] locator` references of the free texts (INSERT OR IGNORE): owners write only the text; a fact with no text still needs its own fact_source row | [source-references](schema/source-references.md)
D-0464 | 2026-12-27 | user | the chat "Organizzazione del database" keeps the register `source` as a general structure (schema, consistency, check `python tools/sources_check.py`); the rows are still written by each system chat in its own block; GitHub/SQL keeps only the folder data/sources/ and the repository | [fact-source](schema/fact-source.md)
D-0465 | 2026-12-27 | user | `source.kind` is a closed list (MANUAL, BOOK, MAGAZINE, WEB, IMAGE, LISTING, OTHER; NULL allowed until Tassonomia fills 900010 and 900011); a new kind is a decision | [fact-source](schema/fact-source.md)
D-0466 | 2026-12-27 | user | `procedure.evidence` added (closed list MANUAL/TESTED/INFERRED), as the other fact tables; `v_fact_source_gap` covers MANUAL procedures with no source | [fact-source](schema/fact-source.md)
D-0467 | 2026-12-27 | user | a producer alone is enough for the party of a dialect; no gap is reported when no source names a developer (same as D-0444) | [lineage](schema/lineage.md)
D-0468 | 2026-12-28 | user | the folder `_to_delete/` (root of the project folder) is where every chat writes its temporary files and folders, in a sub-folder per chat slug; chats never delete, the user empties it; ignored by git | [files](rules/files.md)
D-0469 | 2026-12-28 | user | the public history of the repository is rewritten (git filter-repo, after a full backup bundle, force push by the user): removed _to_delete/site_rules_stray.py, _to_delete/tmp_comx_p107.png, data/sources/zx80_charset.png, data/sources/zx80_keyboard.png and tools/6502/images/ (Apple I ROM images); all 34 commit ids changed, tip tree unchanged; supersedes "the history is not rewritten" of D-0089 | [.gitignore](../.gitignore)
D-0470 | 2026-12-28 | user | the old source columns (`source_id`, `page`, `location` of syntax_form, example, editor_row, firmware_command and other tables) and `entry_source` are removed; the build no longer copies them; `fact_source` is the only place for the source of a row | [fact-source](schema/fact-source.md)
D-0471 | 2026-12-28 | user | survey method: before designing tests or tools every chat surveys the manuals and datasheets in data/sources, the dossiers, what the emulator can show or write (help, presets, ini keys) and asks the owner chats for syntax and observable outputs; after each run the new knowledge goes back to the owners | [test-suites](rules/test-suites.md)
D-0472 | 2026-12-28 | user | Apple-1 glyph bitmaps are MANUAL (glyph.evidence) on the MAME CRC32/SHA1 match of s2513.d2 and the re-runnable script tools/6502/glyph_mame_check.py: an exception to D-0447 (checksums read from mame.exe, no dump file); POM1 glyphs not used | [rule-t](rules/rule-t.md)
D-0473 | 2026-12-28 | user | Replica 1 glyph bitmaps are MANUAL from the listing of its video firmware (a listing of data equals a dump); the Replica 1 has its own set `replica1`; replaces "Replica 1 stays INFERRED" | [rule-t](rules/rule-t.md)
D-0474 | 2026-12-28 | user | several keyboards per machine, modelled like the national variants of charset: table `keyboard`, optional `key_code.keyboard_id`, view `v_effective_key`, check `v_key_keyboard_problem`; PS/2 scan codes of set 2 in `hw_code` with the E0 prefix as high byte; Replica 1 has APPLE2 and PS2 | [keyboard-codes](schema/keyboard-codes.md)
D-0475 | 2026-12-28 | user | `source.kind` is NOT NULL (supersedes the NULL allowed of D-0465) | [fact-source](schema/fact-source.md)
D-0476 | 2026-12-28 | user | FX-700P, PB-100 and PC-4 have no reference emulator (ROMs not dumped): nothing is TESTED or verified, evidence only MANUAL or INFERRED, monitored with tools/tested_check.py | [emulators](systems/emulators.md)
D-0477 | 2026-12-28 | Organizzazione | new tools `tools/gap_by_owner.py` (rows of v_fact_source_gap by owner) and `tools/tested_check.py`, owner Organizzazione del database | [files](rules/files.md)
D-0478 | 2026-12-28 | user | Apple I: character codes 256, screen codes 128 (the display takes the seven low bits); the screen codes of the Replica 1 follow its video firmware (no folding of lower case, $01 clear screen, $02 home) | [apple1-keyboard-glyphs](systems/apple1-keyboard-glyphs.md)
D-0479 | 2026-12-28 | user | the Replica 1 firmware sources (GPL v2 with a ban on commercial use) are public online but are not put in the repository | [apple1-keyboard-glyphs](systems/apple1-keyboard-glyphs.md)
D-0480 | 2026-12-28 | user | where the firmware and the schematics disagree with POM1, they win (the POM1 developer may have changed things without documenting them); the Apple-1 code $7F prints the underscore like $FF (answers the open point on $7F) | [apple1-keyboard-glyphs](systems/apple1-keyboard-glyphs.md)
D-0481 | 2026-12-28 | user | PS/2 keyboard of the Replica 1: a generic ANSI layout drawn by the project (not from a source) gives the positions of the keys | [apple1-keyboard-glyphs](systems/apple1-keyboard-glyphs.md)
D-0482 | 2026-12-28 | user | ZX80 keyboard legends and positions come from the photograph of the Sinclair Collection Site (source 4, kind IMAGE, key_position_evidence PHOTO); the earlier positions from the drawing were wrong (x of the first key of each row 0, 0.5, 0.75, 0.25) | [zx80](systems/zx80.md)
D-0483 | 2026-12-28 | user | every table with an `evidence` column also has `verified` (INTEGER NOT NULL DEFAULT 0, 0/1; only the user sets 1): added to the 40 tables that lacked it and to card_code | [project-rules](rules/project-rules.md)
D-0484 | 2026-12-28 | user | the explanation of the difference between the manual syntax and the rebuilt one is a proved and verified fact: table `syntax_difference` (form_id UNIQUE, kind, description, evidence, verified) | [syntax-forms-types-tree](schema/syntax-forms-types-tree.md)
D-0485 | 2026-12-28 | Organizzazione | syntax_difference.kind gets EXAMPLE (asked by Apple I; when owners use OTHER the closed list grows) | [syntax-forms-types-tree](schema/syntax-forms-types-tree.md)
D-0486 | 2026-12-29 | user | the primary character code of a screen code is the one that a key alone gives (GET/INKEY$); when several are typed by a key alone the owner of the machine chooses; the others are secondary and not typable; stored in `screen_code.primary_character_code`, the site does not derive it (rule A62) | [style-dialect-panels-codes-3](site/style-dialect-panels-screen-codes.md)
D-0487 | 2026-12-29 | user | an attribute is shown in the glyph AND described in the popup whenever the glyph can show it (model: MC6847 semigraphics); variants of a glyph are drawn side by side in the popup, the cell shows the ROM form (default) | [style-dialect-panels-codes-3](site/style-dialect-panels-screen-codes.md)
D-0488 | 2026-12-29 | user | the Screen codes panel (rule A61) has wider cells, the reliability circle of the row, the name of the hardware codes, "Same glyph as" and "Glyph image" with its own circle | [style-dialect-panels-codes-3](site/style-dialect-panels-screen-codes.md)
D-0489 | 2026-12-29 | user | the requests to refine the primary and secondary character codes (rule A62) are handled by Organizzazione from now on; Interfaccia keeps only the display | [character-model](schema/character-model.md)
D-0490 | 2026-12-29 | Organizzazione | rule A62 refined: the primary character code is needed only when several character codes print a screen code; order: a key alone, the fewest modifiers, the owner's choice; none typable is information, not a gap | [character-model](schema/character-model.md)
D-0491 | 2026-12-29 | user | Keyboard codes panel (rule A63): the View menu has the hardware view first (scan code large, matrix X, Y small; X = column, Y = row for matrix machines), then the planes; no hardware view for a keyboard without hardware data; the format of the codes follows the documentation of the machine; reliability circles in the cells; a line on the drawing evidence; note "No key pressed"; release and repeat events are not described | [style-dialect-panels-codes-4](site/style-dialect-panels-codes-4.md)
D-0492 | 2026-12-29 | user | the outcome of a keyboard with no key pressed is in its own table `keyboard_no_key` (kind VALUE or SILENT, value, notes, evidence, verified); `keyboard.hw_code_format` (HEX or DEC) and `keyboard.hw_xy_notes` per keyboard (requested by Interfaccia for rule A63) | [keyboard-codes](schema/keyboard-codes.md)
D-0493 | 2026-12-29 | user | Token codes panel (rule A64): the cell shows the keywords, the byte, x n and the reliability circle; a click opens a popup with one block for each use (keyword, context, notes, sources, the other bytes of the same keyword); no tooltip | [style-dialect-panels-codes-4](site/style-dialect-panels-codes-4.md)
D-0494 | 2026-12-29 | user | Memory panels (rule A65): the map of the areas is drawn from the pointers, with signs for unknown limits (dashed edge with ?, ? gap, boxes of unknown position); pointer addresses in hexadecimal and decimal; sources on pointers, layouts and structures; the column Ev. stays | [style-memory-panels](site/style-memory-panels.md)
