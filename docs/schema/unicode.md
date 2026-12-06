---
owner: chat "Unicode"
scope: Unicode for every glyph: the three cases, source tables, method, versions, inverse/blinking/colour, private-use code points, naming, per-set state, procedures, site display
status: current
last_review: 2026-12-06
cap: 15 KB
---

# Unicode for the glyphs

## The three cases

Every glyph of a machine character set is accounted for in one of three ways:
- (a) `unicode` and `unicode_name` filled: a code point whose shape is the shape of the bitmap (a letter, a punctuation mark, a block element, a Symbols for Legacy Computing graphic such as the sextant blocks).
- (b) `no_unicode` = 1: the glyph was looked at and no code point has that shape (the reason in `notes`). It may also have a private-use code point (below).
- (c) `inverse_of` filled: the glyph is the inverse-video copy of another, which carries the Unicode.

Anything else is "to do", listed by `v_glyph_unicode_todo`; `v_glyph_unicode_coverage` gives the counts per set. Schema checks: `unicode` and `unicode_name` come together, `no_unicode` excludes both.

## Rules

- **When**: the Unicode of every glyph is assigned **when the glyph tables are created**, not afterwards. A dialect chat that creates a character set delivers it with the three cases settled (item 12 of `rules/extraction-checklist.md`). If the table of the machine does not exist, the user is asked for it; if it does not exist at all, it is created (next point).
- **Source and format**: the reference is the table of Rebecca Bettencourt (KreativeKorp, https://www.kreativekorp.com/charset/encoding/), the unofficial but authoritative source: file `x-<machine>.txt` in `data/sources/unicode/`. Hers: `x-zx80.txt`. Ours, created with her method and format (forward list `0xNN<TAB>U+XXXX<TAB># NAME`, blank line, reverse list) and the header `# Auth:` saying that it is ours: `x-fx700p.txt`, `x-comx35-40col.txt`, `x-comx35-80col-v1.0.txt`, `x-comx35-80col-v1.1.txt`, written by `tools/unicode/classify_<machine>.py` (classification checked by hand on the bitmaps) through `tools/unicode/x_tables.py`. No table of hers exists for the FX-700P or the COMX-35 (user's statement). `x-petscii82.txt` (header "PETSCII-82 (C64, C128) Unshifted Interchange Character Set", `# Auth: Rebecca Bettencourt`, 2026-10-10) is hers, downloaded from KreativeKorp by the user as an example; no dialect uses it. It is a reference for how block elements, scan lines and corners are named.
- **Extension of the format** (comment lines, ignored by other readers; read by `tools/unicode/unicode_tables.py`): `# NONE 0xNN <reason>` = examined, no code point has the shape (becomes `no_unicode` = 1 and `notes`); `# PUA 0xNN U+F0000 <name>` right after a NONE line = the glyph has that private-use code point of the registry (name checked against the registry). A glyph not in the table is "to do".
- **Shape, not code number**: the mapping is decided on the bitmap, never on the code alone. A set that looks like ASCII is mapped only after the bitmaps are compared; a code with a different shape is not mapped even when the same code is a letter in ASCII (0x5E of the COMX 80-column board v1.0 is an up arrow). A different drawing of the same letter is that letter (COMX 0x03 is a C without end hooks; 0x79-0x7C are C, O, M, X in a larger drawing). An approximation is never entered as an equivalent: the glyph is NONE and the nearest code point goes in the reason. Duplicated shapes map to the same code point; of two blanks the real space takes U+0020 and the other U+00A0. Blank glyphs on unused codes stay NONE.
- **Cell edges** follow the scan-line convention of Unicode: one row of a 9-row cell is HORIZONTAL SCAN LINE-n (U+23BA row 1, U+23BB row 3, U+23BD row 9; row 6 has no character and is private). Columns and corners of a cell are not eighths unless the cell is 8 wide or 8 high: in the 6x9 COMX cell they are private. Eighths of a block (U+2594, U+2581, U+258F, U+2595, U+1FB70-U+1FB7F) apply to 8x8 cells such as the PETSCII.
- **Version and names**: always the latest Unicode Character Database, kept in `data/sources/unicode/` (UnicodeData.txt, NamesList.txt, Blocks.txt, NameAliases.txt, StandardizedVariants.txt; **18.0.0**, downloaded 2026-12-04, version in ReadMe.txt); never the `unicodedata` module of Python. Official names are read from `UnicodeData.txt` by `tools/unicode/unicode_tables.py` (`load_table`, `glyph_unicode`, `name`; it checks that the name in a table is the official one; it lives in `tools/unicode/` and not in `data/` because `rebuild_all.py` runs every `data/*.py`). Generators call `ut.glyph_unicode(table, code)` and merge the result in the glyph row.
- **Public or local** (user decision 2026-12-06; the README of `data/sources` that GitHub/SQL is writing and the whitelist in `.gitignore` belong to GitHub/SQL): public in the repository are the UCD 18.0.0 text files (Unicode License v3, notice in the README), `pua-b2b.txt` and our four tables; local only are the proposal PDFs and the two tables of Rebecca Bettencourt, `x-zx80.txt` and `x-petscii82.txt`, until her licence is known (https://kreativekorp.com/charset states none). A clone downloads `x-zx80.txt` from there to rebuild the ZX80. A new file in this folder stays local unless the whitelist names it: ask GitHub/SQL.
- **Inverse, blinking, coloured glyphs**: Unicode has no approved standard for them (proposals L2/17-435, L2/19-025, L2/21-235 considered variation sequences for inverse video; their PDFs are in `data/sources/unicode/`; `StandardizedVariants.txt` of 18.0.0 contains none); the project keeps its own convention. An inverse glyph is its own `glyph` row with `inverse_of` pointing at the normal one (only when the bitmap is the exact complement) and no Unicode of its own, except the inverse of a blank, which is U+2588 FULL BLOCK; characters that Unicode does encode as inverse (U+1FB90 INVERSE MEDIUM SHADE and similar) are mapped as characters. Blinking and colour are attributes of the cell or row (`attribute`, `color_mode`, `palette`), never part of the `unicode` column.
- **COMX-35 bitmaps**: in the glyph CSV files the pixels of a row are the low 6 bits of each byte (bit 5 is the leftmost pixel); bits 7-6 are colour bits and are not part of the shape. Reading the high bits gives the wrong shape.

## Private-use code points

A glyph with `no_unicode` = 1 may get a code point of ours in the Private Use Area: `unicode_pua` (one character, plane 15 only: U+F0000-U+FFFFD; the BMP area and plane 16 are not used) and `pua_name` (our own name). `no_unicode` keeps its meaning ("no *standard* code point has this shape"), so such a glyph still has `no_unicode` = 1. Schema checks: `unicode_pua` and `pua_name` come together; `unicode_pua` requires `no_unicode` = 1 and excludes `unicode`, `unicode_name` and `inverse_of`. Views: `v_glyph_unicode_coverage.with_pua` (a subset of `no_equivalent`); `v_effective_glyph` and `v_character` expose `no_unicode`, `unicode_pua`, `pua_name`. Never present a private-use code point as a Unicode character.

- **Registry**: `data/sources/unicode/pua-b2b.txt`, written only by `tools/unicode/pua_registry.py` (`assign`), line `U+F0000<TAB>NAME<TAB>WxH<TAB>rows in hex<TAB># note`. A code point once assigned is never reassigned, moved or reused; **the same bitmap (same width, height and pixels) gets the same code point on every machine and set**; a name is unique. Allocation is the next free code point, so on an empty registry run `classify_fx700p.py` before `classify_comx35.py` (the FX-700P takes U+F0000).
- **Names** are ours, prefix `B2B`, and follow the Unicode pattern of the family: `B2B UPPER EIGHT NINTHS BLOCK` (as UPPER SEVEN EIGHTHS BLOCK), `B2B HORIZONTAL SCAN LINE-6` (as U+23BA-U+23BD), `B2B RIGHT ONE SIXTH BLOCK`, `B2B LEFT ONE SIXTH AND UPPER ONE NINTH BLOCK` (as U+1FB7D, with sixths and ninths of the 6x9 cell). Pictograms are named by what they show (`B2B SPACESHIP`, `B2B AIRLINER LEFT PART 1`, `B2B COMX LOGO PIECE 1`). Names may be changed until the first public release of the site; code points never.
- **Rename**: edit the name in `pua-b2b.txt`, rerun the two `classify_*.py` (they rewrite the `# PUA` lines from the registry), rebuild the database (the user's step). There is no rename function on purpose; add one (it keeps the former name in the note) before the site goes public if needed.

## State (database of 2026-12-06, `v_glyph_unicode_coverage`)

`v_glyph_unicode_todo` is empty: every glyph is settled. 20 glyph rows have a private-use code point: 18 distinct code points (the FX-700P glyph is shared by its three machines).
- ZX80: 128 glyphs, 75 with Unicode, 53 inverse copies.
- FX-700P (three machines): 128 each, 113 with Unicode, 15 without, 1 with a private code point (0x1E, a small capital E with a minus). The 14 other NONE codes are blank (0x3A-0x3F, 0x5A-0x5B, 0x7A-0x7F). Open: 0x7A is a backslash in `bas2fx70.c` but blank in the image of the glyphs; recorded in `OPEN_QUESTIONS` of `data/fx700p.py`; needs the real machine or its ROM.
- Teletype ASR-33 (US, three machines) and UK print head (the pound sign): all mapped. Apple-1 and Replica 1: 64 each, all mapped.
- COMX-35: 40-column ROM V1.00 128 glyphs (106 with Unicode, 22 without, 17 with a private code point, 5 blank); 80-column board v1.0 256 (129 with, 38 without, 89 inverse copies); smaller sets for ROM V1.01-V1.04 and board v1.1. The generator `data/comx35.py` reads the three `x-comx35-*.txt` tables and merges `unicode_pua` and `pua_name`.

## Site display

- Tooltip of a glyph in the character tables: `no_unicode = 1` says "no Unicode equivalent" followed by its notes; a private code point is written `U+Fxxxx` with its name, apart from `unicode`, with the note "project private-use code point, not a Unicode character". The character itself is never drawn (no font has it).
- Machine page, section "Unicode coverage of the character sets" (anchor `#unicode`): per set glyphs / with Unicode / no equivalent / of which with a private code point / inverse copies / to do, from `v_glyph_unicode_coverage`.

## Procedures

- **New machine**: create `x-<machine>.txt` with `classify_<machine>.py` at the time the glyphs are created; shapes with no code point become NONE with the reason; give a private code point only when the user decides (registry rules above).
- **New Unicode version**: replace the files in `data/sources/unicode/`, rerun the name check (`load_table` on every table), look for new blocks and new standardized variation sequences (inverse video), review the NONE glyphs against the new characters.
- **Tables or registry changed**: the database needs a rebuild (the user runs `python rebuild_all.py` with the database disconnected from Letos); chats do not rebuild.
- **Shared-file protocol** for every write (`rules/shared-files.md`).

## Open

- Licence of the tables of Rebecca Bettencourt: if it allows redistribution, tell GitHub/SQL (they would become public).
- 0x7A of the FX-700P (above).
- Procedure for a new Unicode version has never run (first version is 18.0.0).
