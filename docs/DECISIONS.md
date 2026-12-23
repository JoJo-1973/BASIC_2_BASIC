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
| `docs/decisions/schema-editing-characters.md` | Schema: editing, operators, characters, markets (D-0240 and later) | 35 |
| `docs/decisions/site.md` | Site: design, machine page, style rules | 36 |
| `docs/decisions/site-panels-2.md` | Site: dialect page panels and keys, newer (D-0290 and later) | 21 |
| `docs/decisions/site-entry-page.md` | Site: entry page (rules A7 to A22 and later) | 27 |
| `docs/decisions/systems.md` | Systems: decisions and facts of each machine and dialect | 36 |
| `docs/decisions/systems-2.md` | Systems: newer decisions (D-0160 and later) | 18 |
| `docs/decisions/taxonomy.md` | Taxonomy and lineage | 7 |
| `docs/decisions/tests.md` | Tests and verification | 24 |

## Newest decisions






D-0345 | 2026-12-21 | user | popups of the Screen codes: Glyph, Effect, Attributes (code_attribute: CELL for printable codes, FOLLOWING for screen codes interpreted by the hardware), Printed by (primary character code outside the parentheses, from screen_code.primary_character_code, never the lowest by default); the dimmed rows of a glyph come from charset_display, not from a fixed 8 | docs/site/style-dialect-panels.md
D-0346 | 2026-12-21 | user | Screen codes: table Special codes (screen codes interpreted by the hardware) under the first grid of each machine, same form as Control codes, columns Code, Effect, Printed by + optional Mode, Set, Attributes, Notes; the repeated notes of the screen codes (COMX-35 bits 7 and 6, Apple-1 "Same glyph as") leave the rows: a table note, or the popup data | docs/site/style-dialect-panels.md
D-0347 | 2026-12-22 | user | Keyboard codes panel: grid per machine with Plane drop-down (planes by plane_state and modifier, modes first), main plane = keycap plane with keycap legend in the corner of other planes, one popup per key listing all planes, table with Mode column for keyboards without key positions; owners asked for key positions and a keycap-plane flag | docs/site/style-dialect-panels-codes.md
D-0348 | 2026-12-22 | Organizzazione | keyboard positions carry their evidence in key_position_evidence (MATRIX, PHOTO, DIAGRAM); no invented positions; is_keycap marks the main plane | docs/schema/keyboard-codes.md
D-0349 | 2026-12-22 | user | the keyboard drawing is separate from the matrix: layout_x, layout_y, layout_width in half-key steps for staggered rows; two physical keys with the same label (left and right SHIFT) are two rows with key_instance, possibly on the same matrix point; hw_width deprecated | docs/schema/keyboard-codes.md
D-0350 | 2026-12-22 | user | the keyboard scheme of a machine may come from a photograph (evidence PHOTO) when the matrix is not known; COMX-35: photograph Comx-35.jpg (Wikimedia Commons, CC BY-SA 3.0 or GFDL 1.2+), source 599700 | data/comx35_220_layout.py
D-0351 | 2026-12-22 | COMX-35 | every error of the COMX-35 layers has trappable NULL; the 56 Superboard messages that stay at 1 await the user; F&M (CNTL + letter) and 80-column keyword mode are key_code rows; key code 64 = SHIFT + 0 is INFERRED | data/comx35_200_fwerrors.py
D-0352 | 2026-12-22 | user | Apple-1 keyboard layout from the Gerber pads of Willegal's Rev B reproduction (source [22], evidence DIAGRAM, quarter steps); order and legends from the photograph of an original Rev B [20]; RESET and CLEAR SCREEN are user assignments of blank keys outside the matrix | data/apple1.py
D-0353 | 2026-12-22 | Organizzazione | key drawing steps are a quarter of a unit (was half); key_instance is a short upper-case word (LEFT, RIGHT, EXPONENT, MODIFIER...), not only LEFT/RIGHT; hw_width removed from the schema | docs/schema/keyboard-codes.md
D-0354 | 2026-12-22 | user | Keyboard codes: the keyboard is drawn from layout_x, layout_y, layout_width (not from the matrix); the matrix (hw_x, hw_y, hw_code) is real data from schematics or documents and is shown in the popup of the key; key_instance is shown in the popup | docs/site/style-dialect-panels-codes.md
D-0355 | 2026-12-22 | user | keyboard of the Teletype Model 33: the Dartmouth machines (GE-225, GE-235, GE-635) use the 1963 keyboard (bulletin 273B fig. 7-12: ALT MODE where the 1974 keyboard has ESC; layout read on the blurred photo of fig. 1-8); the Altair keeps the 1974 keyboard (574-121-100TC issue 4, ESC); the Altair ALT MODE row (7DH) stays without a position | data/dartmouth.py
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
