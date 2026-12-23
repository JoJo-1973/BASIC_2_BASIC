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
| `docs/decisions/schema-editing-characters-3.md` | Schema: characters, glyphs, Unicode and character sets, newer (D-0358 and later) | 10 |
| `docs/decisions/site-entry-page.md` | Site: entry page (rules A7 to A22 and later) | 27 |
| `docs/decisions/systems.md` | Systems: decisions and facts of each machine and dialect | 36 |
| `docs/decisions/systems-2.md` | Systems: newer decisions (D-0160 and later) | 21 |
| `docs/decisions/taxonomy.md` | Taxonomy and lineage | 7 |
| `docs/decisions/tests.md` | Tests and verification | 24 |

## Newest decisions






D-0370 | 2026-12-23 | Organizzazione | charset_dialect ties a character set to the dialects it belongs to (no row = every dialect of the machine); COMX-35 ties its three ROM sets to their ROM versions | docs/schema/character-sets-and-glyphs.md
D-0371 | 2026-12-23 | Interfaccia web | the site reads character sets and screen codes through v_machine_charset and v_machine_screen_code (sets owned by a hardware module are shown on every machine that hosts it; a shared set is one block) and the sets tied by charset_dialect only on their dialects | docs/site/style-dialect-panels-codes.md
D-0372 | 2026-12-23 | user | generated fonts, documentation sheets and code mapping files go in a new top-level folder charsets/, one subfolder per character set (not per machine), files <slug>.ttf, .bdf, .sheet.pdf, .glyph.txt, .screen.txt, .char-<space>.txt; the sheet is a PDF only (layout to be discussed); hand-checked classifications stay in data/sources/unicode/x-<set>.txt; local until the user declares it public; owner chat Unicode | docs/schema/unicode-charsets.md [the part on "local until public" is superseded by D-0374]
D-0373 | 2026-12-23 | user | code mappings map the control codes that have a real Unicode control equivalent (CR, LF, BEL, ESC) with the Consortium name; the site rule (no Unicode value for control, token, unused and hardware-interpreted codes) is unchanged | docs/schema/unicode-charsets.md
D-0374 | 2026-12-23 | user | charsets/ is PUBLIC (not in .gitignore); only the project's own work goes there: third-party material (tables of other authors such as x-zx80.txt and x-petscii82.txt, fonts or images made by others, ROM dumps) stays in data/sources/, and a third-party file that must sit in charsets/ needs an ignore line asked from GitHub/SQL first | .gitignore [for the font files superseded by D-0379]
D-0375 | 2026-12-23 | user | video-inverse is a style, not a character: a private-use code point B2B INVERSE <official name> stands for the meaning and is shared by all sets (each font draws it its own way; one drawing per code point inside a set); replaces the set tags ZX80, COMX80, V1-1, WITH STRAY PIXELS; Unicode allows no private variation sequences, so private-use code points are the mechanism; registry pua-b2b.txt U+F0000-U+F0076 (119 code points: 23 older, 96 inverse) | docs/schema/unicode-pua.md
D-0376 | 2026-12-23 | Unicode | character set files: the builder lives in tools/charsets/ (reads the database only); first set charsets/zx80-rom/; font and sheet notice "BASIC 2 BASIC, derived from the ROM of the <machine>; rights not assessed", no licence declared; the sheet is a PDF only (layout provisional); mapping files contain only printable codes that show a glyph (no tokens, unused codes or controls) | docs/schema/unicode-charsets.md
D-0377 | 2026-12-23 | user | the ZX80 NEWLINE (character code 118) is mapped to U+000D CARRIAGE RETURN in the character-code mapping (the screen code 118 stays a hardware-interpreted NONE line); controls with a Unicode equivalent chosen by the user get a line (per-set table controls in build_charset.py) | docs/schema/unicode-charsets.md
D-0378 | 2026-12-23 | user | the project's own work is released under CC BY-NC-SA 4.0; material derived from third parties carries a notice (property of the rights holders, non-commercial documentation and preservation only, no licence granted, removal on request); text in docs/rules/rights-and-licence.md | docs/rules/rights-and-licence.md
D-0379 | 2026-12-23 | user | font files (.ttf, .bdf in charsets/) stay local for now because they carry third-party glyph shapes; the documentation sheet (.sheet.pdf, with the third-party notice) and the code mappings (.glyph.txt, .screen.txt, .char-<space>.txt) are public (supersedes the public part of D-0374 for the font files) | docs/rules/rights-and-licence.md
D-0380 | 2026-12-23 | user | the project's code (generators, build scripts, tools, tests) is released under PolyForm Noncommercial License 1.0.0; data and text stay under CC BY-NC-SA 4.0 (D-0378); the root LICENSE says which licence applies to which folders | docs/rules/rights-and-licence.md
D-0381 | 2026-12-23 | user | licensor and attribution of the project: "JoJo-1973" with the repository address (Required Notice and Attribution lines in LICENSE); the full licence texts go in LICENSES/ when the user has copied them | docs/rules/rights-and-licence.md
D-0382 | 2026-12-23 | user | licences by type of file (refines D-0380): programs (*.py, templates/, *.css, *.js, schema.sql) under PolyForm Noncommercial 1.0.0; everything else made by the project (site/ pages, data/*.sql, database included) under CC BY-NC-SA 4.0; LICENSE excludes third-party material (tools/emulators/external/, data/sources/, glyph shapes derived from ROMs, manuals or products) | docs/rules/rights-and-licence.md
D-0383 | 2026-12-23 | GitHub/SQL | LICENSE (notice with links, not the full legal code), Licence section in README.md and data/sources/README.md done; .gitignore ignores charsets/**/*.ttf and charsets/**/*.bdf; sheet PDF and code mappings public (D-0379) | docs/rules/rights-and-licence.md
D-0384 | 2026-12-23 | user | the Emma 02 XML files of the COMX-35 test export are written from a template of the project, without Emma's text or comments, so that no third-party file is in the repository | tests/PROCEDURE.md
D-0385 | 2026-12-23 | GitHub/SQL | the full licence texts are in LICENSES/ (PolyForm-Noncommercial-1.0.0.md, CC-BY-NC-SA-4.0.txt, named by SPDX identifier, copied by the user from the official sites); LICENSE points to them; the docs checks skip LICENSES/ (verbatim texts, not documentation) | docs/rules/rights-and-licence.md
D-0386 | 2026-12-23 | Dartmouth | the ASR-33 glyphs are the cleaned 24x24 version (ASR33_GLYPHS_24 in data/asr33.py, 62 glyphs changed, user-approved); the 16x16 table is removed (too coarse), GLYPH_SIZE is 24; the real database keeps the old bitmaps until rebuild_all.py is run | docs/systems/dartmouth-glyphs.md
D-0387 | 2026-12-23 | Unicode | sets asr33-us (charset ASR33) and asr33-uk (ASR33_UK, pound at code 36) generated in charsets/ (local, not committed) from the 24x24 glyphs; every control code 0-31 and 127 maps to the C0 control of the same number in .char-ascii1963.txt (user decision: the terminal can send all of them, accepting them is the choice of the machine connected) | docs/schema/unicode-charsets.md
D-0388 | 2026-12-23 | user | the sheet PDF of the ASR-33 sets (asr33-us, asr33-uk) is public like the other sheets, with the third-party notice; the glyph shapes derive from the font "TeleType ASR 33 UK" whose licence is not stated (as for D-0379, rights not assessed, removal on request); .ttf and .bdf stay local | docs/rules/rights-and-licence.md
D-0389 | 2026-12-23 | user | Apple-1 character set apple1 (one set for Apple-1 and Replica 1, charsets/apple1/, sheet and mappings public, fonts local); codes with bit 7 set from the keyboard map by meaning (0x80-0x9F to U+0000-U+001F, and 0x00-0x1F to U+0000-U+001F); 0xDF (underscore key, used as backspace) maps to U+005F LOW LINE: the mapping follows the glyph, the use stays in the data of the character code | docs/schema/unicode-charsets.md
D-0390 | 2026-12-23 | user | the codes of the optional Apple-1 underscore key (to fit, X4/Y3) are documented in key_code: Normal $CF, Shift $DF, Control $8F, Shift+Control $9F (is_keycap 0, no cap on the board); $9C has no key on the standard board (rebuild needed) | data/apple1.py
D-0391 | 2026-12-23 | user | COMX-35 40-column character sets generated in charsets/ (comx35-40col-v1.00, v1.01-v1.03, v1.04; local, fonts local, sheets and mappings public); character codes mapped to controls: 128 -> U+000B, 130 -> U+000A, 132 -> U+000D, 134 -> U+007F; cursor codes 129, 131 and 133 have no equivalent and no line | docs/schema/unicode-charsets.md
