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
| `docs/decisions/site-panels-2.md` | Site: dialect page panels and keys, newer (D-0290 and later) | 21 |
| `docs/decisions/site-entry-page.md` | Site: entry page (rules A7 to A22 and later) | 27 |
| `docs/decisions/systems.md` | Systems: decisions and facts of each machine and dialect | 36 |
| `docs/decisions/systems-2.md` | Systems: newer decisions (D-0160 and later) | 18 |
| `docs/decisions/taxonomy.md` | Taxonomy and lineage | 7 |
| `docs/decisions/tests.md` | Tests and verification | 24 |

## Newest decisions






D-0356 | 2026-12-22 | FX-700P | PB-100 keys B, N, M are in the standard order; the cap swap in photograph [17] is a defect of that unit | data/fx700p.py
D-0357 | 2026-12-22 | Dartmouth | the ASR-33 keyboard drawing (layout_*, evidence) lives in data/asr33.py, imported by data/dartmouth.py and data/altair.py; positions are read on drawings and photos (approximate, verified = 0) | data/asr33.py
D-0358 | 2026-12-23 | user | Character sets of a machine that are alternatives (Commodore run-time sets, ASR-33 US/UK print head, COMX 80-column board v1.0/v1.1): one Set drop-down per machine in Character codes, popup of the glyph lists the glyph in every set; no Version selector; revisions that are dialects stay pages; the 80-column board is a module of the Expansion Box usable with any dialect (not tied to one) | docs/site/style-dialect-panels-codes.md
D-0359 | 2026-12-23 | user | the COMX-35 generators carry a three-digit order number (comx35_NNN_topic.py, steps of 10, comx35.py stays first) instead of a growing run of z; sorted names keep the load order of build_database.py | data/comx35_*.py
D-0360 | 2026-12-23 | Interfaccia web | Character codes grids read the codes of the dialect and the codes of the firmware of its machines (v_machine_character_code): Apple-1 shows 256 cells instead of 3, the ASR-33 machines their sets | docs/site/style-dialect-panels-codes.md
D-0361 | 2026-12-23 | user | Character sets and screen codes of a shared device (Teletype ASR-33) belong to its hardware module and are shown on every machine that hosts it (option B); schema change requested | docs/site/style-dialect-panels-codes.md
D-0362 | 2026-12-23 | user | fonts and mappings: a font is made per distinct screen code -> bitmap, a mapping per (space of codes, function code -> character); ZX80 1/1, FX-700P 1/1, ASR-33 2/2 (US, UK), Apple-1 1/1, COMX-35 40 columns 1 mapping 3 fonts (V1.00, V1.01-V1.03, V1.04), COMX-35 80 columns 2/2 (v1.0 arrow at 0x5E, v1.1 caret); a font may have several mappings and is indexed by Unicode | docs/schema/unicode-state.md
D-0363 | 2026-12-23 | user | two levels of mapping tables: the exact one (one drawing per code point, from which a font is made; supersedes the part of D-0050 saying a different drawing of the same letter is that letter) and an optional approximation table pua-b2b-approx.txt mapping private-use code points to the nearest characters, applied only if the user chooses | docs/schema/unicode-pua.md
D-0364 | 2026-12-23 | user | COMX 40-column private-use code points: 0x74-0x77 B2B COMX SMALL LOGO PIECE 1-4 (U+F0007-U+F000A, renamed), 0x79-0x7C B2B COMX LARGE LOGO PIECE 1-4 (U+F0013-U+F0016), 0x03 B2B LATIN CAPITAL LETTER C WITHOUT HOOKS (U+F0012); the approximation table gives C, O, M, X and C | docs/schema/unicode-pua.md
D-0365 | 2026-12-23 | user | mapping table format is the official one of the Unicode Consortium (Format A) with the header fields of draft L2/99-326: 0xNN<TAB>0xXXXX<TAB># NAME, no reverse list, private-use code points as ordinary lines after the # NONE line | docs/schema/unicode.md
D-0366 | 2026-12-23 | user | inverse glyphs: a complement that is an existing character takes it, otherwise a private-use code point B2B INVERSE <original name> (needs a schema change, requested from Organizzazione, not implemented) | docs/schema/unicode-pua.md
D-0367 | 2026-12-23 | user | Teletext contiguous and separated mosaics are Unicode characters (sextants U+1FB00-U+1FB3B, separated sextants U+1CE51-U+1CE8F, separated quadrants U+1CC21-; UCD 18.0.0 checked), no private-use code point; colour and flash cannot be in a static font and are documented in the notes of the set | docs/schema/unicode-state.md
D-0368 | 2026-12-23 | user | character sets and screen codes of a shared device (Teletype ASR-33) belong to its hardware module and are shown on every machine that hosts it (v_machine_charset, v_machine_screen_code) | docs/schema/character-sets-and-glyphs.md
D-0369 | 2026-12-23 | user | an inverse glyph is classified like any other: unicode or unicode_pua with name B2B INVERSE <name>, never both (implements the inverse-glyph rule of D-0366) | docs/schema/character-sets-and-glyphs.md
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
