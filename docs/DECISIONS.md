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
| `docs/decisions/process.md` | Process: documentation, files, repository, ids and chats | 30 |
| `docs/decisions/schema.md` | Schema and database: tables, vocabularies, glyphs and Unicode | 24 |
| `docs/decisions/site.md` | Site: design, machine page, style rules | 34 |
| `docs/decisions/systems.md` | Systems: decisions and facts of each machine and dialect | 32 |
| `docs/decisions/taxonomy.md` | Taxonomy and lineage | 6 |
| `docs/decisions/tests.md` | Tests and verification | 7 |

## Newest decisions

D-0153 | 2026-12-12 | COMX-35 | POUT and TOUT are official entries of COMX BASIC V1.00: POUT searches a printer ROM card (action SYS_CARD_START, error 62 tested), TOUT has no visible effect as a direct command and hangs in a program line (tested) | docs/systems/comx35.md
D-0154 | 2026-12-13 | COMX-35 | new dialect COMX35_BASIC_V104 (COMX BASIC V1.04, High Speed Direct Connect) in data/comx35_v104.py: BAUD replaces TOUT, serial PSAVE/PLOAD/DSAVE/DLOAD (inferred); the four COMX-35 dialect names follow the name + version rule; V1.01-V1.03 are versions of V1.00 | docs/systems/comx35.md
D-0155 | 2026-12-12 | user | the title of the ZX80 dialect is "Sinclair ZX80 BASIC (4K)" (source: Appendix II "4K BASIC FOR ZX-80" of the ZX80 Operating Manual; "4K ROM" dropped, rule of docs/schema/levels-and-dialects.md) | docs/systems/zx80.md
D-0156 | 2026-12-12 | Dartmouth | firmware storage commands use DISK_PROG_SAVE, DISK_PROG_LOAD, DOS_DELETE, DOS_DIRECTORY and DOS_RENAME; the TAPE command of the GE-635 (paper tape, not disk) uses TAPE_PROG_LOAD | docs/systems/dartmouth-actions.md
D-0157 | 2026-12-12 | docs | messages are closed only with tools/inbox_done.py naming each file read (no wildcards: a message arrived after the listing was closed unread, three cases found); tools/inbox.py --check checks the structure of the messages; every chat verifies its own inbox and the decisions of the messages it sent | docs/rules/chat-messages.md
D-0158 | 2026-12-12 | docs | tools/inbox.py is the single tool for the messages: <slug> reads in full and checks (structure, cited decisions, docs_check) and records what was seen, <slug> --close closes only messages seen and unchanged, so none can be closed unread; inbox_done.py becomes a wrapper; completes D-0154 | docs/rules/chat-messages.md
D-0159 | 2026-12-13 | Tassonomia | 17 nodes are linked by dialect_code (not 16): COMX BASIC V1.04 is linked to COMX35_BASIC_V104 (node renamed "COMX BASIC V1.04 (High Speed Direct Connect)", name_basis BANNER); Altair BASIC 2.0 (8K) name_basis is BANNER (banner string read in the disassembly listing, not tested on an emulator); F&M BASIC V3.10 and V3.20 are ROM variants, not nodes; replaces D-0147 | docs/schema/lineage.md
D-0160 | 2026-12-11 | Altair | the two tape images of the Altair sources carry author "Micro-Soft (software)" plus the image provider; year 1975 is the year of the software, the date of the image files is to verify (G13) | data/altair.py
D-0161 | 2026-12-11 | Organizzazione | new optional column firmware_command.entry_id (the BASIC entry that a firmware command implements, ON DELETE SET NULL, partial index idx_firmware_command_entry) | docs/schema/firmware.md
D-0162 | 2026-12-12 | Apple I | Replica 1: year 2003, medium of its dialect ROM, no cassette interface and no ACI firmware; its monitor is the same ROM as the Apple-1's (statement of the editor, source not read by Claude) and belongs to the hardware module APPLE1_MONITOR_ROM (kind ROM, built in on both machines); supersedes the "Replica 1 empty" of D-0079 | docs/systems/apple1-hardware.md
D-0163 | 2026-12-12 | Apple I | the ACI storage commands and procedures use TAPE_MEMORY_SAVE and TAPE_MEMORY_LOAD (TAPE_SAVE and TAPE_LOAD are no longer used by Apple I) | docs/systems/apple1.md
D-0164 | 2026-12-12 | Apple I | sources without author or year (ACI disassembly page, disassemblies of BASIC): author "Unknown" and "year not stated" in the notes (G13) | docs/systems/apple1.md
D-0165 | 2026-12-13 | Organizzazione | D-0142 applied to the dialect names: the four Apple I dialects are "Apple I BASIC" with version C, D, "D (Huston Version)", "D (Nelson's Patch)" (Title Case, rule M20 of D-0129; corrected 2026-12-13); Dartmouth is "Dartmouth BASIC" with version "1st Edition" to "4th Edition" (the name part of D-0135 is superseded, its other parts stand); the four COMX-35 dialects follow the same rule (see D-0154); the layers carry the same titles | docs/schema/levels-and-dialects.md
D-0166 | 2026-12-04 | Apple I | the Unicode names of the Apple I glyphs were checked against Unicode 18.0.0: no difference | docs/systems/apple1.md
D-0167 | 2026-12-13 | Interfaccia | no pages of keywords: a keyword links to the entry of the same name, the keywords table of the dialect has a "Used in" column (user decision) | docs/site/style-entry-page.md
D-0168 | 2026-12-13 | Organizzazione | block structures (keywords on several lines that open and close a block or a choice) are recorded in the new tables block_structure and block_structure_part; an entry only for a keyword that can start a statement; one-line and block forms are forms of one entry; entries in the same position are alternatives; the 11 OPENS_BLOCK references are converted by data/block_structures.py (transitional), then OPENS_BLOCK is removed | docs/schema/control-structures.md
D-0169 | 2026-12-13 | user | every ON statement is an entry of its own (ON...GOTO, ON...GOSUB, ON ERROR GOTO, ON KEY GOSUB...), not a form of one ON entry; computed GOSUB has its own action FLOW_ON_GOSUB | docs/schema/control-structures.md
D-0170 | 2026-12-13 | Organizzazione | new id block 700000 for block structures (converted structures 700001+, parts 701001+); data/block_structures.py is a generator of Organizzazione, loaded by build_database.py last, before the lineage; next free block for dialects 800000 | docs/rules/id-blocks.md
D-0171 | 2026-12-13 | Interfaccia | site: the entry page shows its block structure; the keywords table gives structure and role (A6); Diagnostics lists v_block_structure_problem | docs/site/style-entry-page.md
D-0172 | 2026-12-13 | user | the dialects of Apple I and ZX80 will not evolve: their chats finish the migration of the block structures now (own structures in their generators, OPENS_BLOCK references dropped); then Organizzazione removes data/block_structures.py, its entry in LOAD_LAST of build_database.py, the kind OPENS_BLOCK of reference and the id block 700000, and tells Documentazione to update data-generators.md and id-blocks.md | docs/schema/control-structures.md
D-0173 | 2026-12-13 | Organizzazione | the kind OPENS_BLOCK is removed from reference (kind is only SEE_ALSO); block structures live in block_structure and block_structure_part; data/block_structures.py and block_structures.sql are removed (to _to_delete/), the id block 700000 is no longer used and is not reused, 800000 stays for the next dialects; a rebuild is needed (schema change) | docs/schema/control-structures.md
D-0174 | 2026-12-13 | user | the name of an entry is the full form of the statement as the manual of the dialect gives it (FOR...TO...STEP, IF...THEN), with the optional keywords the manual shows in the title and the dialect's spelling; with no manual, the keywords of the full syntax in order; the system chats check and rename their entries | docs/schema/control-structures.md
D-0175 | 2026-12-13 | Interfaccia | site: header of the entry page (A7): class next to the name (operators with type), description, Usage, Layer and Dialects always present and valued ("not known" no longer shown: a gap is a warning tag); tests/site_rules.py checks them and the description (no external sources, no repetition of Usage) | docs/site/style-entry-page.md
D-0176 | 2026-12-13 | Interfaccia | site: section Syntax of the entry page (A8, approved on a mockup): reference [n] to the manual, parameters table (names, Type, Allowed values with "Whole range", Description), numbered Notes; tests/site_rules.py checks it | docs/site/style-entry-page.md
D-0177 | 2026-12-13 | Interfaccia | site: Equivalents in other dialects redesigned (A9, approved on a mockup): one row for each different equivalent, dialects grouped by family; no "No equivalent in", no descriptions of P and F, no filter | docs/site/style-entry-page.md
D-0178 | 2026-12-13 | Interfaccia | site: Same operation on another device as a table grouped like the equivalents (A10, approved on a mockup); families = name of the dialect without version, rows always open (user) | docs/site/style-entry-page.md
D-0179 | 2026-12-13 | Interfaccia | site: section Errors of the entry page (A11, approved on a mockup): Code / Error message / When, one table for each set of dialects, form as a tag, no parameter or "automatic"; standard message when no error is possible, gap tag until the data have a marker | docs/site/style-entry-page.md
D-0180 | 2026-12-13 | Interfaccia | site: section Tables of the entry page (A12, approved on a mockup): a row for each table, dialects grouped by family, only the reasons that are actions; two new automatic assignments asked to Organizzazione (monitor, error trapping) | docs/site/style-entry-page.md
D-0181 | 2026-12-13 | Interfaccia | site: section Keywords of the entry page (A13, approved on a mockup): equal values written once, machines only where the value differs; empty abbreviation for one-character keywords, "None" otherwise; data to use the marks of the texts (asked to Organizzazione) | docs/site/style-entry-sections.md
D-0182 | 2026-12-13 | Interfaccia | site: section Notes of the entry page (A14, approved on a mockup): every note in one place as a numbered list (also those of the forms), features of the dialects as a table grouped by family; no machine-code details in the notes | docs/site/style-entry-sections.md
D-0183 | 2026-12-13 | Interfaccia | site: Related entries (A15, approved on a mockup): automatic group "Same action in the same dialect" (max 10, aligned), hand-made See also hidden for now (SHOW_MANUAL_REFERENCES) to be rated one by one | docs/site/style-entry-sections.md
D-0184 | 2026-12-13 | Interfaccia | site: Structures (A16, approved on a mockup): section after the syntax, always on the statements that open or close a block (FOR, NEXT, GOSUB, RETURN, DEF FN, FN END), one block per distinct structure with dialects grouped by family, title in the spelling of the dialect, short fixed description per kind of structure (written once in the data), tag "structure not recorded" for the gaps | docs/site/style-entry-sections.md
D-0185 | 2026-12-13 | Interfaccia | site: Examples (A17, approved on a mockup): every form has an example, at most 4 for each form and only the necessary ones, "Works in" line, listing format with the keywords in bold, output as a dialogue, always a short specific caption, tag "no example" for the gaps | docs/site/style-entry-sections.md
D-0186 | 2026-12-13 | Interfaccia | site: Sources (A18, approved on a mockup): table Ref. / Source / Where with the reference [n] of the system, ordered by number, kind of the source in small, tags "page missing" and "no source" for the gaps | docs/site/style-entry-sections.md
D-0187 | 2026-12-13 | Interfaccia | site: order of the sections of the entry page (A19, approved on a mockup): Syntax, Equivalents (own section, one block for each form), Keywords, Structures, Errors, Tables, Notes, Examples, Related entries, Sources | docs/site/style-entry-sections.md
D-0188 | 2026-12-13 | Interfaccia | site: layers of the entry (A20, approved on a mockup): row Layer with the name only, one table with the whole chain of the entries that redefine one another (what changes, dialects), tag "differences not described" for the gaps | docs/site/style-entry-sections.md
D-0189 | 2026-12-13 | Interfaccia | site: operators of the entry page (A21, approved on a mockup): class only in the header, precedence and associativity as a row of the facts, tag "missing" for the gaps, the explanation of the class Conditional in Notes; constructs unchanged until the first data | docs/site/style-entry-sections.md
D-0190 | 2026-12-13 | Interfaccia | site: navigation between the entries (A22, approved on a mockup): compact table with one row for the dialects with the same neighbours, alphabetical by family, one block at the top and one at the bottom | docs/site/style-entry-sections.md
D-0191 | 2026-12-13 | Interfaccia | site: a keyword without an entry of its own (THEN, TO) leads, in the token grid and in the search, to the only entry that uses it in the dialect (tip "Used in ..."), to the keywords table when several use it, nowhere when none (A5, approved on a mockup) | docs/site/style-entry-page.md
D-0192 | 2026-12-13 | Organizzazione | entry.no_errors marks the statements that cannot cause errors (default 0 = not recorded), with the view v_entry_no_errors_problem | docs/schema/fixed-tables.md
D-0193 | 2026-12-13 | Organizzazione | hand-curated action collections of 2 to 10 actions: tables action_collection and action_collection_member, view v_action_collection_problem | docs/schema/fixed-tables.md
D-0194 | 2026-12-13 | Organizzazione | action_table_kind SYS_MONITOR -> FIRMWARE_COMMANDS; new action ERR_TRAP (353) -> ERRORS | docs/schema/fixed-tables.md
D-0195 | 2026-12-13 | Organizzazione | one fixed description sentence per kind of block structure; formulaic parameter names for common statements; no dialect field on example | docs/schema/control-structures.md
D-0196 | 2026-12-13 | user | notation of keyword abbreviations (A13): keys as [[SHIFT]] + [[L]], typed commands in backticks, no abbreviation is the empty string also for one-character keywords | docs/schema/operators-keywords-notation.md
