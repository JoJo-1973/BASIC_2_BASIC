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
| `docs/decisions/site-panels-2.md` | Site: dialect page panels and keys, newer (D-0290 and later) | 22 |
| `docs/decisions/schema-editing-characters-3.md` | Schema: characters, glyphs, Unicode and character sets, newer (D-0358 and later) | 24 |
| `docs/decisions/rights.md` | Rights, licences and third-party material (D-0378 and later) | 8 |
| `docs/decisions/site-entry-page.md` | Site: entry page (rules A7 to A22 and later) | 27 |
| `docs/decisions/systems.md` | Systems: decisions and facts of each machine and dialect | 36 |
| `docs/decisions/systems-2.md` | Systems: newer decisions (D-0160 and later) | 21 |
| `docs/decisions/taxonomy.md` | Taxonomy and lineage | 7 |
| `docs/decisions/tests.md` | Tests and verification | 24 |

## Newest decisions






D-0392 | 2026-12-24 | user | the internal GE-235 emulator is brought to the accuracy of DTSS.EXE on the Dartmouth suite and promoted to test emulator; DTSS.EXE stays the arbiter for odd cases; two non-reproducible cases tolerated; after the user's confirmation the emulator folder moves into tools/emulators/ (assemblers, disassembler and tokeniser stay in tools/gecos); replaces "the GE-235 tools never move" for the emulator part | docs/systems/emulators.md
D-0393 | 2026-12-24 | user | the knowledge on how DTSS.EXE/DTSS-Win behaves is ONE file, docs/systems/dtss-model.md (owner Dartmouth); the section in dartmouth-verification.md is a pointer; obsolete files are proposed to the user, nothing is deleted | docs/systems/dtss-model.md
D-0394 | 2026-12-24 | user | GE-235 emulator consolidation (D-0392): the unexplained cases are two (programs without END, DATA over 64 values), both tolerated | docs/systems/emulators.md
D-0395 | 2026-12-24 | user | the raw logs of DTSS-Win are kept in tests/dartmouth/logs/ (current names in logs/, first numbering in logs/old-numbering/, other sessions in logs/exploration/), not in the DTSS-Win folder; future logs are archived on arrival | tests/PROCEDURE.md
D-0396 | 2026-12-24 | user | the GE-235 emulator is accepted as test emulator (v7: 636 of 667 cases identical to DTSS-Win, 31 tolerated or equivalent) and lives in tools/emulators/ge235/; tools/gecos keeps the disassembler, tables, checks and thin shims with the old names; DTSS.EXE stays the arbiter for odd cases; the backend of tools/testsuite that runs it is still to do | docs/systems/emulators.md
D-0397 | 2026-12-24 | user | popups of Character codes, Screen codes and Keyboard codes open on click only (no hover); a second click on the same cell, Escape or a click elsewhere closes them (A39, A42) | docs/site/style-dialect-panels-codes.md
D-0398 | 2026-12-24 | user | every character code, screen code and key code has a name decided by the machine owner: printable = the printed character; not printable = the keycap; control code = the name usual for that machine; in doubt ask, do not invent (A44) | docs/site/style-dialect-panels-codes.md
D-0399 | 2026-12-24 | user | character grids: the table "Differences between revisions" is removed; a set with a base set opens with "only the glyphs that differ from the base set" checked; the new cell format (A44 names, keyboard = paper background, action = highlighted name, wider equal cells, wider panel) is tried on every machine and is NOT frozen yet; in the control codes table "Typed as" has one key combination per line | docs/site/style-dialect-panels-codes.md
D-0400 | 2026-12-24 | user | codes have names: screen_code.name (nullable, new); FX-700P $FE COLON, $FF EOL; ZX80 code 1 Quote, screen 118 NEWLINE; Apple-1 $80-$9F named after the key (CTRL + key), $DF BACKSPACE, 0-31 and $7F unnamed; Altair 03H/0FH CTRL + C/O; COMX UNUSED unnamed, 80-column controls 2,6,8,12,17,20 descriptive; keys pressed together joined by " + "; rebuild needed | docs/schema/character-model.md
D-0401 | 2026-12-24 | user | two versions of the Teletype ASR-33: TELETYPE_ASR33 (290001, 1963, ALT MODE, GE machines) and TELETYPE_ASR33_ESC (290002, 1974, ESC, Altair); sources Bulletin 273B fig. 7-12 and 574-121-100TC fig. 12; years of use and Altair BASIC pairing not known; note 5 (ALT MODE) to verify | data/asr33.py
D-0402 | 2026-12-24 | Organizzazione | a printable code may have an effect: character_code.action is allowed on PRINTABLE (Altair @ cancels the line, _ deletes the last character) | schema.sql
D-0403 | 2026-12-24 | user | the popup of a character cell shows the action of a printable code too (Altair: @ cancels the line); two ASR-33 modules (1963 original with ALT MODE, 1974 with ESC) chosen by dartmouth, names per machine as the owners answered | docs/site/style-dialect-panels-codes.md
D-0404 | 2026-12-24 | user | where a photograph and a diagram differ, the photograph wins (applied to the legends of the ASR-33 module 290002, ESC keyboard: X-ON on Q, X OFF on S, BELL on G, RUB OUT) | data/asr33.py
D-0405 | 2026-12-24 | user | the photo of the ALT MODE keyboard (data/sources/dartmouth/ASR-33_ALT_MODE.jpg, undated, provenance not recorded) shows HERE IS, REPT and BREAK: the names of the 1963 module follow the legends visible on it | data/asr33.py
