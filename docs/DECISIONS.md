---
owner: chat "Documentazione"
scope: decision log, one line per decision (date, chat, summary, link); the history lives here, not in the reference files
status: draft
last_review: 2026-12-06
cap: 40 KB (append-only log)
---

# Decision log

Format, one line each, newest at the bottom of its day:

`D-NNNN | YYYY-MM-DD | chat | summary (<= 200 characters) | link or "-"`

Codes are never reused. A superseded decision stays in the log with `SUPERSEDED by D-NNNN`.
The log is filled in phase 3 from the dated sections of `PROJECT.md` (text moved, not rewritten)
and from the files absorbed from the other chats. Until then the entries below are those of the
reorganization itself.

D-0001 | 2026-12-06 | user | chat "Documentazione" owns `docs/` and `PROJECT.md`; PROJECT.md frozen for other chats | docs/_inbox/
D-0002 | 2026-12-06 | user | nothing is deleted without the user's confirmation; request messages go to `docs/archive/` after absorption | -
D-0003 | 2026-12-06 | user | documents in English; replies to the user in Italian | -
D-0004 | 2026-12-06 | user | each system chat writes its own dossier `docs/systems/<system>.md`; Dartmouth, Apple I and Altair migrate last | -
D-0005 | 2026-12-06 | user | Unicode dossier in `docs/schema/unicode.md` (Unicode is not a machine) | -
D-0006 | 2026-12-06 | Documentazione | GE-235 has its own dossier `docs/systems/ge235.md` (Dartmouth dossier already above the 15 KB cap) | -
D-0007 | 2026-12-06 | Documentazione | site documents live in the folder `docs/site/` (several files, each under the cap), not in a single file named site.md | -
D-0008 | 2026-12-06 | user | Documentazione corrects the obsolete lines of PROJECT.md about the taxonomy CSV and C9 (phase 3) | docs/_inventory/ABSORB_LIST.md
D-0009 | 2026-11-21 | - | project language is English; identifiers, files, site and documentation are in English | docs/rules/project-rules.md
D-0010 | 2026-11-27 | - | feature catalogue extended with STRING_STORAGE and ARRAY_BASE (from the Apple I analysis); later kinds in data/base.sql | docs/schema/features-and-examples.md
D-0011 | 2026-11-29 | user | every entry of every dialect must have at least one usage example from the start; examples by Claude are verified = 0 | docs/schema/features-and-examples.md
D-0012 | 2026-12-04 | - | block 900000+ reserved for the lineage generator after the collision with COMX (both started at 500000) | docs/rules/id-blocks.md
D-0013 | 2026-12-05 | COMX-35 | COMX-35 sub-blocks 520000-590000 assigned to modules, firmware, cards, DOS/USB, 80col, expbox, printer, F&M | docs/rules/id-blocks.md
D-0014 | 2026-12-06 | Documentazione | section "Data and dialects" of PROJECT.md split into id-blocks, data-generators, features, notation and per-system files; original archived | docs/archive/data-and-dialects_moved-verbatim_2026-12-06.md
D-0015 | 2026-11-27 | - | usage mode (DIRECT/PROGRAM/BOTH) replaces the COMMAND category; per dialect | docs/schema/entry-usage-and-implementation.md
D-0016 | 2026-11-27 | - | context tokens: a keyword may have several tokens per machine, one per context (Apple I analysis) | docs/schema/lexicon-and-syntax.md
D-0017 | 2026-11-28 | user | unimplemented tokens become entries with implemented = 0; unused slots stay notes (proposal of the web chat) | docs/schema/entry-usage-and-implementation.md
D-0018 | 2026-11-28 | user | key_code holds hardware encoding (hw_code or hw_x/hw_y), is_modifier, and planes (modifier column) | docs/schema/keyboard-codes.md
D-0019 | 2026-11-28 | user | control-code names: shared vocabulary ascii_control, machine.char_encoding says whether they apply | docs/schema/control-codes.md
D-0020 | 2026-11-28 | user | ASR-33: ESC ($1B) and ALT MODE ($7D) are two distinct keys; the Teletype manual is authoritative | docs/systems/dartmouth-asr33-keyboard.md
D-0021 | 2026-11-28 | user | the ZX80 ROM listing is the final proof where it disagrees with data entered by the editor; ZX80 key planes K mode, L mode, SHIFT | docs/systems/zx80.md
D-0022 | 2026-11-29 | - | one test procedure for every dialect (chat "Test e verifica esempi"), common driver tools/testsuite/suite.py | docs/rules/test-suites.md
D-0023 | 2026-11-29 | user | Dartmouth terminal commands (HELLO, OLD, NEW, BYE...) are firmware of the machines, not entries | docs/schema/entry-usage-and-implementation.md
D-0024 | 2026-11-30 | user | ZX80 test suite closed: all examples verified against a reference emulator | docs/systems/zx80.md
D-0025 | 2026-12-04 | database | colour modes, palettes and rgb_source rules (proposal of the COMX-35 chat) | docs/schema/colour-and-palettes.md
D-0026 | 2026-12-04 | database | type of variables fixed by suffix, DEFxxx declarations, dialect default; numeric constants with base marks | docs/schema/variable-types-and-base-marks.md
D-0027 | 2026-12-06 | docs | Dartmouth dossier split into dartmouth, dartmouth-card-basic, dartmouth-punched-cards, dartmouth-firmware, dartmouth-verification, ge235, ge235-compiler-analysis; original kept in docs/archive/dartmouth_moved-verbatim_2026-12-06.md | docs/systems/dartmouth.md
D-0028 | 2026-12-06 | docs | DATA limit stated as 64 values on DTSS-Win and 1280 in the object (5120 dropped); DIM about 2060; GOSUB 161 levels; FOR 13 compile / 26 run | docs/systems/dartmouth.md
D-0029 | 2026-12-06 | user | Letos is only for consulting the database; data are edited only in data/*.py, schema.sql and base.sql | docs/rules/project-rules.md
D-0030 | 2026-12-06 | user | data/sources is managed by the chat GitHub/SQL (what is kept and what is public) | PROJECT.md
D-0031 | 2026-12-06 | docs | PROJECT.md replaced by the thin version (6 KB); the 230 KB original is docs/archive/PROJECT_frozen_2026-12-06.md | PROJECT.md
D-0032 | 2026-12-04 | - | glyphs are drawn in colour only for sets with color_mode row_bits or glyph and a default palette with RGB; coloured glyphs on grey #808080 | docs/site/design-rules.md
D-0033 | 2026-12-05 | user | three themes (amber default, red, green) in light and dark; favicon: pixel-art BASIC prompt (option M) | docs/site/design-rules.md
D-0034 | 2026-12-05 | user | notes in tables follow one criterion: NOTE_SHARE 0.25, NOTE_MIN_ROWS 5, column notes as numbered references in the header | docs/site/design-rules.md
D-0035 | 2026-12-05 | user | site is a reference work: same information, same form everywhere; nothing is added (sections, buttons, columns) without agreement | docs/STYLE_SITE.md
D-0036 | 2026-12-05 | user | machine page: BASIC information always open; each firmware section has Description, UI, General syntax, Commands; empty = None | docs/site/machine-page.md
D-0037 | 2026-12-05 | user | no More button or collapsed text in descriptions; no Grammar of the line section; descriptions at full width; Syntax column never wraps | docs/site/machine-page.md
D-0038 | 2026-12-05 | user | Actions page: wide layout, scroll box with sticky header and first column, closed groups, category filter only (no dialect menu) | docs/site/machine-page.md
D-0039 | 2026-12-05 | user | Commands order: CARD by number, then CALL (@C040,n) without CARD, then CALL (@xxxx); the Syntax column lists every access | docs/site/machine-page.md
D-0040 | 2026-12-05 | user | module with several firmware: one section each, titled <module name> - <firmware name> | docs/site/machine-page.md
D-0041 | 2026-12-05 | user | firmware.notes is not shown as a whole; what matters must become structured data (commands, ROM table, messages) | docs/site/machine-page.md
D-0042 | 2026-12-05 | user | musical notes stay on the dialect page; Unicode coverage and hardware tables go to Diagnostics > Machine data | docs/site/machine-page.md
D-0043 | 2026-12-06 | user | site rules live in docs/STYLE_SITE.md and are checked by tests/site_rules.py after every scratch build | docs/STYLE_SITE.md
D-0044 | 2026-12-05 | user | machine facts of ZX80 and FX-700P: TEXT_ONLY for pseudo-graphic characters; FX-700P, PB-100 and PC-4 are identical except the RAM (video, sound, peripherals) | docs/systems/fx700p.md
D-0045 | 2026-12-05 | database | hardware_module, machine_hardware_module, layer.hardware_module_id, dialect_layer.presence, layer_relation and module firmware; dialects are families, never one per subset of modules | docs/schema/hardware-modules.md
D-0046 | 2026-12-05 | database + COMX-35 | firmware_access (via CARD/CALL/CALL_SELECT, outcome RUNS/ERROR/NOT_ASSIGNED/UNDEFINED, UNIQUE (firmware_id, syntax)) and v_firmware_alias replace the custom printer tables; CARD Pm = CALL (@C040,m-1) | docs/schema/firmware.md
D-0047 | 2026-12-05 | database | machine_peripheral has automatic ids (no row refers to it) | docs/schema/machine-page.md
D-0048 | 2026-12-06 | database | the extraction checklist has item 13 (modules) and item 14 (machine data: video, sound, peripherals, colours, notes) | docs/rules/extraction-checklist.md
D-0049 | 2026-12-04 | user | glyphs with no Unicode shape get a private-use code point of ours (plane 15, registry pua-b2b.txt): never reassigned, same bitmap = same code point; names (prefix B2B) may change until the first public release | docs/schema/unicode.md
D-0050 | 2026-12-04 | user | shape rule: a different drawing of the same letter is that letter (COMX 0x03 = C, 0x79-0x7C = C O M X); an approximation is NONE with the nearest code point in the reason | docs/schema/unicode.md
D-0051 | 2026-12-04 | user | cell edges follow the scan-line convention (U+23BA, U+23BB, U+23BD for rows 1, 3, 9 of nine); columns and corners of the 6x9 cell are private | docs/schema/unicode.md
D-0052 | 2026-12-04 | user | blank glyphs on unused codes stay NONE (only the space maps); no Bettencourt table exists for FX-700P or COMX-35, ours are used | docs/schema/unicode.md
D-0053 | 2026-12-06 | user + COMX-35 | dialect COMX-35 Superboard BASIC (id 550001): core + Superboard layer required, DOS / printer / 80 columns optional, no box layer | docs/systems/comx35.md
D-0054 | 2026-12-06 | COMX-35 | DOS ROM: 52 directory entries, 6 open files, error 133 "not yet open"; the handler at $B600/$B700 is not in the dump fdc.bin | docs/systems/comx35.md
D-0055 | 2026-12-06 | COMX-35 | bit 0 of the video command OUT 5 = access to character memory (CDP1869 datasheet) | docs/systems/comx35.md
D-0056 | 2026-12-01 | Dartmouth | GE-235 suite on the emulator with --dtss-win: LOG_EMU_T001_T243.TXT (md5 fd08b4e0), 227 of 243 identical to DTSS-Win | docs/systems/ge235.md
D-0057 | 2026-12-01 | Dartmouth | programs without END: the rule "last line without its first character" does not reproduce on the object; known difference; noend_fill stays off | docs/systems/ge235.md
D-0058 | 2026-12-01 | Dartmouth | DATA over 64 values: hypothesis (not proved) of a restart at 0o20001 at the first disk call; closes 21 tests and T039 | docs/systems/ge235.md
D-0059 | 2026-12-05 | Dartmouth | RELATIONAL_COMPOUND/RELATIONAL_REVERSED, type features and machine data entered in dartmouth.py, verified 0 | docs/systems/dartmouth.md
D-0060 | 2026-12-06 | Dartmouth | the emulator rule for numbers below 0.1 is not confirmed (DTSS-Win prints 4.12519 E-2, 1.00000 E-7, 1000000 for 1E6); LOG(0) and 0 to a negative power give -/+5.78960 E 76 | docs/systems/ge235.md
D-0061 | 2026-12-01 | Test e verifica esempi | limits of DTSS-Win fixed by bisection: same constant up to 239 PRINT lines, distinct constants up to 75, DATA up to 64 values (65: NO END INSTRUCTION); see D-0028 | docs/systems/dartmouth-verification.md
D-0062 | 2026-12-04 | Test e verifica esempi | Apple I suite run on POM1 1.9.8 with the Terminal Card: C 62, D 61, H 58, N 60 PASS; UND2, UND3, ERR11H become observations (they depend on RAM) | docs/rules/test-suites.md
D-0063 | 2026-12-04 | Test e verifica esempi | suite.py --compare expands wildcards (PowerShell does not) | docs/rules/test-suites.md
D-0064 | 2026-11-29 | Altair | BASIC 1.0 is the base layer and 2.0 a layer above it (ADD/REPLACE/REMOVE); the 2SIO variant of 1.0 is not a dialect | docs/systems/altair.md
D-0065 | 2026-11-29 | Altair | console ASR-33 on a serial board, no video, so no glyph tables (glyph question still open) | docs/systems/altair.md
D-0066 | 2026-12-05 | Altair | machine video TELEPRINTER / TEXT_ONLY / EXPANSION; modules ALTAIR_88_SIO and ALTAIR_88_2SIO without layer | docs/systems/altair.md
D-0067 | 2026-12-05 | Altair | RELATIONAL_COMPOUND = sequence of tokens, RELATIONAL_REVERSED = Yes, DEFAULT_NUMERIC_TYPE = Floating point, TYPE_DECLARATION = None, MIXED_NUMERIC_MODES = Not applicable (verified 0); no &H or &O constants | docs/systems/altair.md
D-0068 | 2026-12-06 | Altair | CONTROL codes checked, no corrections; the actions OUT, INP, WAIT, NULL, FRE are linked to entries | docs/systems/altair.md
D-0069 | 2026-12-01 | Tassonomia | node Telebasic rev. 1 (Dartmouth compiler, 8 February 1965) between 2nd and 3rd edition: VERSION, edges UNVERIFIED, reserve 21 | docs/schema/lineage.md
D-0070 | 2026-12-04 | Tassonomia | COMX/EMMA-02 request applied: ROM variants of a few bytes without proof of a language change stay out (Super BASIC 1.45-1.47, COMX V1.01-V1.03, BASIC3 V0.0/V1.1, fpb_color); reserves 22-24; RCA BASIC3 VERIFIED, developer Ron Cenker | docs/schema/lineage.md
D-0071 | 2026-12-04 | Tassonomia | SOURCE_ID of lineage.py is 900000 (collision with comx35.py) | docs/rules/id-blocks.md
D-0072 | 2026-12-05 | Tassonomia | COMX DOS is an EXTENSION child of COMX BASIC; F&M BASIC V2.00 an EXTENSION (reserve 22 closed); Superboard BASIC a DIALECT child of the V1.00-V1.03 group (reserve 25); the 80-column board only as a relation; F&M V3.10/V3.20 ROM variants | docs/schema/lineage.md
D-0073 | 2026-12-05 | user | the database is the source of information, no parallel support tables: taxonomy/Nodi_BASIC_con_produttore.csv deleted; the tree and the relations file stay as reference text | docs/schema/lineage.md
D-0074 | 2026-12-06 | Tassonomia | COMX_BASIC, F&M BASIC V2.00 and Superboard linked to the database (14 linked nodes); COMX DOS and V1.04 have no dialect | docs/schema/lineage.md
D-0075 | 2026-12-04 | Apple I | RELATIONAL_COMPOUND, RELATIONAL_REVERSED and the type features entered for Apple I (verified 0); no rows in type_declaration | docs/systems/apple1.md
D-0076 | 2026-12-05 | Apple I | forms with no effect have the action SYS_NO_EFFECT; USR MEM_CALL, ^ OP_POWER, HIMEM/LOMEM MEM_GET_*; per-layer notes only where versions differ (form_action_note for OFF in Huston) | docs/systems/apple1.md
D-0077 | 2026-12-05 | Apple I | entries that depend on uninitialised RAM (HIMEM in D, PLOT and OFF in Huston) are described as such; the emulator keeps RAM at zero | docs/systems/apple1.md
D-0078 | 2026-12-05 | user | verified = 1 only on what the cases passed on POM1 cover entirely (8 features, 22 errors) | docs/systems/apple1.md
D-0079 | 2026-12-05 | Apple I | Apple-1 machine data: native video, text only, black and white (inferred from the signal), no sound, cassette on expansion (ACI); the ACI stays firmware, no hardware module; Replica 1 empty | docs/systems/apple1.md
D-0080 | 2026-12-06 | Apple I | character_code.kind follows the ROM: $DF is CONTROL (backspace) | docs/systems/apple1.md
D-0081 | 2026-12-06 | user | data/sources: only the files read by the generators and the project's own work are public (list in .gitignore, rules in data/sources/README.md); third-party material stays local | docs/_inbox/GITHUB_SQL_data_sources_2026-12-06.md
D-0082 | 2026-12-06 | user | the two ZX80 images already in the public history (commits edb4975 and 5a1b886) stay: the history is not rewritten | docs/_inbox/GITHUB_SQL_data_sources_2026-12-06.md
D-0083 | 2026-12-06 | user | T004 and T027 stay with the manual's expected value; the DTSS-Win difference is kept in the notes | docs/systems/dartmouth-verification.md
D-0084 | 2026-12-06 | user | COMX requests and plans archived in docs/archive/comx35/; project-intro.md and TODO.txt archived (TODO items moved to OPEN_QUESTIONS.md) | docs/archive/
D-0085 | 2026-12-06 | docs | tools/docs_check.py checks the documentation (index, front matter, caps, paths and links, DECISIONS format); to be called at the end of rebuild_all.py by its owner | PROJECT.md
D-0086 | 2026-12-06 | docs | messages between chats are files in per-chat inboxes docs/_inbox/<slug>/, read with tools/inbox.py (confirmed by the user) | docs/rules/chat-messages.md
D-0087 | 2026-12-06 | docs | ZX80/ZX81 and Casio FX-700P pass from Organizzazione to two new chats (ZX80/ZX81 and FX-700P) once the pending items are closed; ZX81 is an additional goal of the ZX80 chat and has its own id block 600000 | docs/rules/id-blocks.md
D-0088 | 2026-12-06 | docs | growth rules: docs_check warns from 80% of the cap and at 120 days without review; DECISIONS.md over its cap rotates old decisions to docs/archive in blocks with a summary line; files are split, never cut | docs/rules/project-rules.md
D-0089 | 2026-12-06 | user | data/sources: only generator inputs and the project's own work are public (whitelist in .gitignore, 118 files; rules in data/sources/README.md); third-party material stays local; the two ZX80 images already in the history stay (history not rewritten) | docs/_inbox/_done/documentazione/2026-12-06-1210_github-sql_data-sources-public-plan.md
D-0090 | 2026-12-06 | user | the mapping tables of Rebecca Bettencourt (x-zx80.txt, x-petscii82.txt) stay local until their licence is known | docs/_inbox/_done/documentazione/2026-12-06-1225_github-sql_data-sources-plan-amendment.md
D-0091 | 2026-12-06 | user | runsuite.py (Apple I), tests/apple1/basic.suite and make_tests.py (Dartmouth) deleted as obsolete, superseded by tools/testsuite/suite.py and tests.json | docs/rules/test-suites.md
D-0092 | 2026-12-06 | Test e verifica esempi | DIM on DTSS-Win: 2000 accepted (T046), 2500 refused (T071), tested; the figure about 2060 comes from the formula and is inferred, not tested | docs/systems/dartmouth.md
D-0093 | 2026-12-04 | Apple I | verified = 1 only on what the passed POM1 cases cover in full (8 features, 22 entry errors); user decision; POM1 results: C 62, D 61, H 58, N 60 PASS | docs/systems/apple1.md
D-0094 | 2026-11-29 | Altair | BASIC 1.0 is the core layer and 8K 2.0 a layer on top (two dialects); the console is a Teletype ASR-33, the machine has no video | docs/systems/altair.md
D-0095 | 2026-12-05 | COMX-35 | dialect COMX-35 Superboard BASIC (550001): core plus Superboard layer, DOS, printer and 80 columns optional, no box layer; firmware_access replaces the custom printer tables | docs/systems/comx35.md
D-0096 | 2026-12-05 | Organizzazione | a dialect is a family; never one dialect per subset of hardware modules; machine facts (video, sound) filled for ZX80 and FX-700P; machine_peripheral.id is automatic | docs/schema/hardware-modules.md
D-0097 | 2026-12-04 | Tassonomia | ROM variants of a few bytes without proof of a change of the language stay out of the taxonomy (reserves 22-24); COMX DOS is an EXTENSION node; 14 nodes are linked to a dialect | docs/schema/lineage.md
D-0098 | 2026-12-06 | ZX80-ZX81 | the ZX80 dossier is split by topic into zx80, zx80-codes-and-memory, zx80-rom-check and zx80-keyboard (it was at 92% of its cap) | docs/systems/zx80.md
D-0099 | 2026-12-06 | user | ZX81 is not added yet: announced with its own generator and id block 600000, work not started | docs/systems/zx80.md
D-0100 | 2026-12-06 | Organizzazione | ZX80 and FX-700P handed over to the chats ZX80-ZX81 and Casio FX-700P; Organizzazione keeps schema, base.sql, rebuild_all.py and docs/schema/ | docs/rules/chat-messages.md
D-0101 | 2026-12-06 | Apple I | the Apple I BASIC images are local files in data/sources/apple1/images/, not published; the test suite builds them in memory | docs/systems/apple1.md
D-0102 | 2026-12-06 | Dartmouth | DIM on DTSS-Win: 2000 accepted, 2500 and larger refused (5000 too); the limit between 2000 and 2500 is not bisected; the 5000 in data/dartmouth.py is a valid but weaker bound | docs/systems/ge235-compiler-analysis.md
D-0103 | 2026-12-06 | Dartmouth | dartmouth.md split: control structures, limits and errors moved to dartmouth-limits-and-errors.md (it was at 85% of its cap) | docs/systems/dartmouth-limits-and-errors.md
D-0104 | 2026-12-06 | Apple I | apple1.md split: WozMon and ACI firmware commands, keyboard, character codes, glyphs and machine page moved to apple1-hardware.md (it was at 82% of its cap) | docs/systems/apple1-hardware.md
D-0105 | 2026-12-06 | Casio FX-700P | FX-700P dossier and generator checked against the sources now in data/sources/fx700p/ (additions only: sources 100012-100015, five fixed memory addresses, peripheral notes); a rebuild is needed for the new rows to reach the database | docs/systems/fx700p.md
D-0106 | 2026-12-06 | GitHub/SQL | .gitignore whitelist in place: 109 files of data/sources are public; _preview/ and tools/6502/images/ are ignored (local only); rules in data/sources/README.md | data/sources/README.md
D-0107 | 2026-12-06 | Casio FX-700P | the Tandy PC-4 Programming Guide confirms the character arrays K$(0)-K$(9) (memories K-T; A(0)-A(9) are A-J); recorded in source 100008 and the dossier; not tested on the FX-700P | docs/systems/fx700p.md
D-0108 | 2026-12-06 | Dartmouth | DIM limit measured on DTSS-Win (cases T244-T290): a short program accepts 2063 elements and refuses 2064; with 40 more lines the limit is 1946; the limit is on (rows+1)*(columns+1) and agrees with (8190 - ploc)/2; D-0092 and D-0102 are superseded | docs/systems/dartmouth-limits-and-errors.md
D-0109 | 2026-12-06 | Interfaccia web | a reference [n] (also "[1] pp. 1-2") shows the source details (title, author, year, URL, pages) over the cursor; the pages leave the running text; [n] = first id of the system block + n | docs/STYLE_SITE.md
D-0110 | 2026-12-06 | Interfaccia web | typed text (commands, keys, reserved and ignored characters) is set apart from the running text; in the data it goes between backticks | docs/STYLE_SITE.md
D-0111 | 2026-12-06 | Interfaccia web | every firmware Description has the table ROM range | Content, never an empty Content, one row per block or per different content; no range shows "not recorded" | docs/STYLE_SITE.md
D-0112 | 2026-12-06 | Interfaccia web | UI holds only the interaction with the user (entering commands, editing keys) and the table Key | Effect with key names, never codes | docs/STYLE_SITE.md
D-0113 | 2026-12-06 | Interfaccia web | keys to press in texts are written [[KEY]] and shown as key caps; commands and characters stay in backticks (style B of the mock-up); the reference tip box is approved | docs/STYLE_SITE.md
D-0114 | 2026-12-06 | Interfaccia web | General syntax format for every firmware: description, Values and Special characters only when they apply (each character marked), "What the firmware remembers" = paragraph + table Kept/Set by/Used by/Starts as; "State" and "Commands and state" removed | docs/STYLE_SITE.md
D-0115 | 2026-12-06 | Organizzazione | new column firmware.state_description (Markdown, nullable) for the site text "What the firmware remembers"; firmware.rom_range may carry the content in brackets for the ROM range | Content table | docs/schema/firmware.md
D-0116 | 2026-12-06 | COMX-35 | Superboard screen-editor keys use the keyboard codes: CNTL-R $8C, CNTL-S $87 (manual A.2), not letter minus 64 | docs/systems/comx35.md
D-0117 | 2026-12-06 | Casio FX-700P | rule G7 of STYLE_SITE applied to the FX-700P data: keys to press are written [[KEY]], typed commands in backticks (12 rows of data/fx700p.py); no value changed; a rebuild is needed | docs/systems/fx700p.md
D-0118 | 2026-12-06 | Interfaccia web | key names come from the machine keyboard table (key_code) and the dialect descriptions, ASCII names only as a fallback; the Key column of the UI table uses key caps like the running text | docs/STYLE_SITE.md
D-0119 | 2026-12-06 | Interfaccia web | Key column of the UI table: one name of the key per line (aliases from key_code), the effect never repeats the key name; the check G7 reports commands and keys not marked in the text | docs/STYLE_SITE.md
D-0120 | 2026-12-06 | Interfaccia web | references, keys and backticks are turned into marks on every page (entries, keywords, diagnostics, index included); tests/site_rules.py scans the whole site for what is left as text | docs/STYLE_SITE.md
D-0121 | 2026-12-06 | Interfaccia web | the answers of the computer are written {{READY}} in the data (fenced block marked output for several lines) and shown with a green tint (style B of the mock-up) | docs/STYLE_SITE.md
D-0122 | 2026-12-06 | Casio FX-700P | rule G10 of STYLE_SITE applied to the FX-700P data: what the computer displays or answers is written between double braces ({{ERR 2}}, {{42}}, ...), 15 texts of data/fx700p.py; no value changed; a rebuild is needed | docs/systems/fx700p.md
D-0123 | 2026-12-06 | Dartmouth | rules G7 and G10 applied to the firmware texts of the GE-225/235/635; S is a reserved character only in the Datanet-30 executive of 1965 (listing [12] line 1310); in the October 1964 executive and the GE-635 it is only a key pressed while the computer types (a line with S alone not verified) | data/dartmouth.py
D-0124 | 2026-12-11 | Interfaccia web | general rules for machine pages M13-M17 and G11 (UI and General syntax only for a pseudo-language, ascending versions, Connected to / Requires / Enables the dialect for cards, Description only describes, errors in the dialect table, one key cap for each key); | build_site.py, templates/machine.html, tests/site_rules.py, docs/STYLE_SITE.md
D-0125 | 2026-12-11 | Interfaccia web | M18 (command names without the syntax, no meaning of parameter values in descriptions) and G12 (links machine:CODE#section, keyword with a form for each device linking to the machine page) | build_site.py, tests/site_rules.py, docs/STYLE_SITE.md
D-0126 | 2026-12-11 | Interfaccia web | M19: the calls that run no command are rows of the Commands table (Not assigned / Error / Not known), no separate table | build_site.py, templates/machine.html, tests/site_rules.py, docs/STYLE_SITE.md
D-0127 | 2026-12-11 | Interfaccia web | G13: references of a machine page numbered 1, 2, 3 in order of appearance, table Sources always last (# | Title | Author | Publisher | Year | URL); references of up to six digits ([80002]) resolved | build_site.py, templates/machine.html, tests/site_rules.py, docs/STYLE_SITE.md
D-0128 | 2026-12-11 | Interfaccia web | G13 changed: the number of a source is its place in the list of sources of the system, the same on all pages of the machine (not the order of appearance); the table Sources lists all the sources of the system; chapters and sections stay in the tip | build_site.py, tests/site_rules.py, docs/STYLE_SITE.md
D-0129 | 2026-12-11 | Interfaccia web | M20: Title Case for names of cards, modules, firmware and dialects; sentence case for site headings and command names; check in tests/site_rules.py | tests/site_rules.py, docs/STYLE_SITE.md
D-0130 | 2026-12-11 | Interfaccia web | M21: the paragraph on the state of a firmware is a note at the top of Commands; the table Kept | Set by | Used by | Starts as and the heading are removed for every firmware | templates/machine.html, tests/site_rules.py, docs/STYLE_SITE.md
D-0131 | 2026-12-11 | docs | docs/STYLE_SITE.md (at 80% of its cap) is split by page: it stays the entry file with the general rules (G), docs/site/style-machine-page.md holds rules M, docs/site/style-other-pages.md the dialect page, Actions page and the rest; rule codes do not change | docs/STYLE_SITE.md
D-0132 | 2026-12-11 | Organizzazione | new table firmware_language_command for the commands of a pseudo-language read by a firmware (COMX-35 plotter PL-80: Text and Graphics), separate from firmware_command (entry points); the section title of a firmware is its name alone when it starts with the module name, otherwise module name - firmware name | docs/schema/firmware.md
D-0133 | 2026-12-11 | Interfaccia web | STYLE_SITE.md split by page (entry, docs/site/style-machine-page.md, docs/site/style-other-pages.md); General syntax shows the table firmware_language_command by group; M22-M23 colour and palette tables (Notes column only when useful, long notes under the table, fixed layout) | docs/STYLE_SITE.md, docs/site/style-machine-page.md, build_site.py, templates/machine.html, static/style.css, tests/site_rules.py
D-0134 | 2026-12-11 | Tassonomia | rule M20 (Title Case) applies to the taxonomy node names that carry a dialect name (4 Dartmouth editions and Apple I Nelson's patch); the other node names keep their form; the build of lineage.sql stops until the generators of Dartmouth and Apple I match the new dialect names | data/sources/lineage/lineage_node.csv
D-0135 | 2026-12-11 | Dartmouth | dialect names follow M20: Dartmouth BASIC (1st Edition) to (4th Edition), firmware Datanet-30 Executive (1965); the layer names are not renamed until Interfaccia says they are shown; authors added to three sources (G13) | data/dartmouth.py
D-0136 | 2026-12-11 | Interfaccia web | G13: a source without year is accepted (shown n.d.) when it is of kind WEB with URL or its notes say year not stated; title and author stay required; a dialect version is not repeated after the name when it only differs in capitals; the text of the prompt of the UI is Markdown | docs/STYLE_SITE.md, build_site.py, templates/machine.html, tests/site_rules.py
D-0137 | 2026-12-11 | Interfaccia web | G14: no link inside a link; the references of the cards of the index are marks, not links (the card of the FX-700P was broken by a reference-link inside the card link) | build_site.py, tests/site_rules.py, docs/STYLE_SITE.md
D-0138 | 2026-12-11 | Interfaccia web | M24: the syntax of the commands of the firmware sections follows the grammar of the dialect entries (render_syntax.py): [ ] optional, < a | b > choices, ... repeated, parameters by name without angle brackets, no example values | docs/site/style-machine-page.md, tests/site_rules.py
D-0139 | 2026-12-12 | Organizzazione | actions of storage and devices reorganised: TAPE_/DISK_/LINK_ x PROG/DATA/MEMORY x SAVE/LOAD/VERIFY (27), DOS_*, HW_* (printer, joystick), FILE_* unchanged; group renamed Storage and devices; action.family and v_equivalence_near for the same operation on different media; old codes deprecated (action.deprecated, v_deprecated_action_use) and deleted when unused; Dartmouth (DTSS) is DISK; a command that prints is not HW_ | docs/schema/syntax-forms-types-tree.md
D-0140 | 2026-12-12 | Organizzazione | actions for what prints on the printer: PRINTER_PRINT, PRINTER_LIST, PRINTER_DUMP, PRINTER_COPY_SCREEN (ids 293-296), not HW_*; the storage and device actions are migrated by all system chats and the old codes are deleted when v_deprecated_action_use is empty; syntax-forms-types-tree.md split, storage actions moved to storage-actions.md | docs/schema/storage-actions.md
D-0141 | 2026-12-12 | Organizzazione | storage and device actions migration complete: the 11 old codes are deleted (TAPE_SAVE, TAPE_LOAD, TAPE_VERIFY, TAPE_SAVE_DATA, TAPE_LOAD_DATA, DISK_SAVE_MEMORY, DISK_DELETE, DISK_RESET, PROG_RENAME, IO_PRINTER, IO_JOYSTICK_ENABLE); DISK_DIRECTORY became DOS_DIRECTORY; 52 actions added (ids 257-351); a RAM disk or bank is DISK_; counts unchanged on a scratch rebuild (701 form links, 286 firmware command links, 7 procedure links) | docs/schema/storage-actions.md
