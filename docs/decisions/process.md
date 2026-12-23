---
owner: chat "Documentazione"
scope: Process: documentation, files, repository, ids and chats (decisions D-0001 to D-0225 moved from docs/DECISIONS.md, one line each)
status: stable
last_review: 2026-12-12
cap: 15 KB
---

# Decisions: Process: documentation, files, repository, ids and chats

Format as in `docs/DECISIONS.md`. Newer decisions (those still in `docs/DECISIONS.md`) win over these.

D-0001 | 2026-12-06 | user | chat "Documentazione" owns `docs/` and `PROJECT.md`; PROJECT.md frozen for other chats | docs/_inbox/
D-0002 | 2026-12-06 | user | nothing is deleted without the user's confirmation; request messages go to `docs/archive/` after absorption | -
D-0003 | 2026-12-06 | user | documents in English; replies to the user in Italian | -
D-0004 | 2026-12-06 | user | each system chat writes its own dossier `docs/systems/<system>.md`; Dartmouth, Apple I and Altair migrate last | -
D-0005 | 2026-12-06 | user | Unicode dossier in `docs/schema/unicode.md` (Unicode is not a machine) | -
D-0006 | 2026-12-06 | Documentazione | GE-235 has its own dossier `docs/systems/ge235.md` (Dartmouth dossier already above the 15 KB cap) | -
D-0007 | 2026-12-06 | Documentazione | site documents live in the folder `docs/site/` (several files, each under the cap), not in a single file named site.md | -
D-0008 | 2026-12-06 | user | Documentazione corrects the obsolete lines of PROJECT.md about the taxonomy CSV and C9 (phase 3) | docs/_inventory/ABSORB_LIST.md
D-0009 | 2026-11-21 | - | project language is English; identifiers, files, site and documentation are in English | docs/rules/project-rules.md
D-0012 | 2026-12-04 | - | block 900000+ reserved for the lineage generator after the collision with COMX (both started at 500000) | docs/rules/id-blocks.md
D-0013 | 2026-12-05 | COMX-35 | COMX-35 sub-blocks 520000-590000 assigned to modules, firmware, cards, DOS/USB, 80col, expbox, printer, F&M | docs/rules/id-blocks.md
D-0014 | 2026-12-06 | Documentazione | section "Data and dialects" of PROJECT.md split into id-blocks, data-generators, features, notation and per-system files; original archived | docs/archive/data-and-dialects_moved-verbatim_2026-12-06.md
D-0027 | 2026-12-06 | docs | Dartmouth dossier split into dartmouth, dartmouth-card-basic, dartmouth-punched-cards, dartmouth-firmware, dartmouth-verification, ge235, ge235-compiler-analysis; original kept in docs/archive/dartmouth_moved-verbatim_2026-12-06.md | docs/systems/dartmouth.md
D-0029 | 2026-12-06 | user | Letos is only for consulting the database; data are edited only in data/*.py, schema.sql and base.sql | docs/rules/project-rules.md
D-0030 | 2026-12-06 | user | data/sources is managed by the chat GitHub/SQL (what is kept and what is public) | PROJECT.md
D-0031 | 2026-12-06 | docs | PROJECT.md replaced by the thin version (6 KB); the 230 KB original is docs/archive/PROJECT_frozen_2026-12-06.md | PROJECT.md
D-0071 | 2026-12-04 | Tassonomia | SOURCE_ID of lineage.py is 900000 (collision with comx35.py) | docs/rules/id-blocks.md
D-0084 | 2026-12-06 | user | COMX requests and plans archived in docs/archive/comx35/; project-intro.md and TODO.txt archived (TODO items moved to OPEN_QUESTIONS.md) | docs/archive/
D-0085 | 2026-12-06 | docs | tools/docs_check.py checks the documentation (index, front matter, caps, paths and links, DECISIONS format); to be called at the end of rebuild_all.py by its owner | PROJECT.md
D-0086 | 2026-12-06 | docs | messages between chats are files in per-chat inboxes docs/_inbox/<slug>/, read with tools/inbox.py (confirmed by the user) | docs/rules/chat-messages.md
D-0089 | 2026-12-06 | user | data/sources: only generator inputs and the project's own work are public (whitelist in .gitignore, 118 files; rules in data/sources/README.md); third-party material stays local; the two ZX80 images already in the history stay (history not rewritten) | docs/_inbox/_done/documentazione/2026-12-06-1210_github-sql_data-sources-public-plan.md
D-0090 | 2026-12-06 | user | the mapping tables of Rebecca Bettencourt (x-zx80.txt, x-petscii82.txt) stay local until their licence is known | docs/_inbox/_done/documentazione/2026-12-06-1225_github-sql_data-sources-plan-amendment.md
D-0098 | 2026-12-06 | ZX80-ZX81 | the ZX80 dossier is split by topic into zx80, zx80-codes-and-memory, zx80-rom-check and zx80-keyboard (it was at 92% of its cap) | docs/systems/zx80.md
D-0100 | 2026-12-06 | Organizzazione | ZX80 and FX-700P handed over to the chats ZX80-ZX81 and Casio FX-700P; Organizzazione keeps schema, base.sql, rebuild_all.py and docs/schema/ | docs/rules/chat-messages.md
D-0101 | 2026-12-06 | Apple I | the Apple I BASIC images are local files in data/sources/apple1/images/, not published; the test suite builds them in memory | docs/systems/apple1.md
D-0103 | 2026-12-06 | Dartmouth | dartmouth.md split: control structures, limits and errors moved to dartmouth-limits-and-errors.md (it was at 85% of its cap) | docs/systems/dartmouth-limits-and-errors.md
D-0104 | 2026-12-06 | Apple I | apple1.md split: WozMon and ACI firmware commands, keyboard, character codes, glyphs and machine page moved to apple1-hardware.md (it was at 82% of its cap) | docs/systems/apple1-hardware.md
D-0106 | 2026-12-06 | GitHub/SQL | .gitignore whitelist in place: 109 files of data/sources are public; _preview/ and tools/6502/images/ are ignored (local only); rules in data/sources/README.md | data/sources/README.md
D-0148 | 2026-12-12 | COMX-35 | sub-block 510000-519999 of the COMX block registered for COMX BASIC V1.04 (HSDC): dialect 510001, layer 510002, sources 510101-510102, entries 512000-512004, syntax nodes from 6,600,001; the core keeps 500000-509999 | docs/rules/id-blocks.md
D-0149 | 2026-12-12 | docs | the decision log is split by topic in docs/decisions/ (process, schema, site, systems, taxonomy, tests); docs/DECISIONS.md keeps the newest decisions, Documentazione moves them to their topic file when it passes 12 KB; 17 superseded or duplicated decisions moved to docs/archive/DECISIONS_superseded_2026-12-12.md; D-0088 replaced | docs/decisions/
D-0157 | 2026-12-12 | docs | messages are closed only with tools/inbox_done.py naming each file read (no wildcards: a message arrived after the listing was closed unread, three cases found); tools/inbox.py --check checks the structure of the messages; every chat verifies its own inbox and the decisions of the messages it sent | docs/rules/chat-messages.md
D-0158 | 2026-12-12 | docs | tools/inbox.py is the single tool for the messages: <slug> reads in full and checks (structure, cited decisions, docs_check) and records what was seen, <slug> --close closes only messages seen and unchanged, so none can be closed unread; inbox_done.py becomes a wrapper; completes D-0154 | docs/rules/chat-messages.md
D-0222 | 2026-12-14 | user | the chat "Disassemblatore GE-235" has its own inbox, slug ge235; the slug dartmouth is only the chat Dartmouth (the GE-235 chat had written as dartmouth); four messages on the reliability of the emulator run_basic.py --dtss-win against DTSS-WIN.EXE reassigned to ge235 | docs/rules/chat-messages.md
D-0225 | 2026-12-14 | GitHub/SQL | .gitignore ignores site_check.txt (report of the site check written by rebuild_all.py: local only) and docs/_inbox/_seen/ (record of the messages each chat has read, D-0158); a change to .gitignore is requested to GitHub/SQL by message, not made by another chat | .gitignore
D-0227 | 2026-12-14 | docs | a message with decisions to log is closed only after the decisions are written in docs/DECISIONS.md and checked; tools/inbox.py lists such messages when it shows the inbox and reminds when closing them | docs/rules/chat-messages.md
D-0229 | 2026-12-14 | user | the dialect names stay (Apple I BASIC C, D...): the relation between the revisions of a dialect (Apple I BASIC A, B -> C -> D) is shown on the dialect page from the lineage and in a fixed sentence in the notes of the dialect, not by renaming (the word "Revision" is in no source) | data/apple1.py
D-0233 | 2026-12-14 | user | G14 when in doubt, ask: show the case, propose alternatives, wait for the user choice, then change and report (valid for everything) | docs/STYLE_SITE.md
D-0237 | 2026-12-14 | user | the custom tables (custom_table, 28 rows, all COMX-35 layers) are no longer shown on the dialect page; their information is in the firmware cards of the machine page | templates/dialect.html
D-0238 | 2026-12-14 | user | the custom tables are removed from the diagnostics page too (they were shown on no other page: the machine page uses only the ROM layout table to compute the address range of the firmware card) | templates/diagnostics.html
D-0242 | 2026-12-17 | user | table kind DEVICE_CODES is optional: excluded from the table_status gap check | docs/_inbox/organizzazione/2026-12-17-1155_interfaccia_device-codes-check.md
D-0247 | 2026-12-14 | user | Dartmouth 4th-edition STRING is STRING_DYNAMIC | docs/systems/dartmouth.md
D-0248 | 2026-12-14 | user | Dartmouth line-number parameters are Long literals (lines up to 99999, more than 65535) | docs/systems/dartmouth.md
D-0251 | 2026-12-14 | user | Altair FLOAT32 is signed with a 24-bit mantissa and is SINGLE; ASC gives SINGLE; the 2.0 string is STRING_DYNAMIC | docs/systems/altair.md
D-0265 | 2026-12-18 | user | the maximum length of a program line, in characters and in tokens, is a dialect feature (LINE_MAX_CHARS, LINE_MAX_TOKENS) in the section Program lines and statements | data/base.sql
D-0271 | 2026-12-19 | user | the test of strings as arrays of characters is a mandatory check of the test suite (all dialects) | docs/_inbox/test/2026-12-19-1255_interfaccia_mandatory-check.md
D-0272 | 2026-12-19 | user | G15 no redundancy: a note never repeats what another column, another table or the data model says (cases of Apple I and ZX80 variable kinds listed) | docs/STYLE_SITE.md
D-0301 | 2026-12-20 | docs | docs/INDEX.md is split: docs/INDEX_sources.md (data/sources) and docs/INDEX_archive.md (docs/archive) are generated by tools/docs_index.py; docs_check reads the three | tools/docs_index.py
D-0327 | 2026-12-21 | user | new chat Emulatori (slug emulatori) owns tools/emulators/ (shared CPU/device framework; one evaluation card per machine, internal vs external emulator, in the system dossier); internal-emulator results are INFERRED and only decide which cases the user runs on the reference emulator (TESTED); reference emulators stay Emma, POM1, DTSS-Win, EightyOne, a second one joins only by user decision; third-party binaries, ROMs and sources are not put in the public repository | tools/emulators/
D-0328 | 2026-12-21 | user | third-party emulators are installed by the user in tools/emulators/external/<name>/ and test binaries (ZEXDOC, 6502 functional test, 1802 test ROMs) in external/_testbins/; the folder is never in the repository (.gitignore by GitHub/SQL) and the documentation tools skip it | tools/emulators/
D-0329 | 2026-12-21 | user | the shared emulator framework lives in tools/emulators/ (core/, cpu/, devices/, machines/), owner chat Emulatori; existing internal emulators (tools/1802, z80, 6502, gecos, 8080) stay with their owners until retrofit, with an import shim at the old path | docs/systems/emulators.md
D-0338 | 2026-12-21 | user | data/sources/MANUALS.md is the local inventory of manuals, datasheets and service notes for every chat (generated by tools/docs_manuals.py, never published); chats read the documents of a system and its chips before testing, writing an emulator or importing a system | PROJECT.md
