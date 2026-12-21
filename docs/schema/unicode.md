---
owner: chat "Unicode"
scope: Unicode for every glyph, entry file: the three cases, source tables, method, release in force, inverse/blinking/colour; links to the private-use code points and to state, site display and procedures
status: current
last_review: 2026-12-20
cap: 15 KB
---

# Unicode for the glyphs

## The three cases

Every glyph of a machine character set is accounted for in one of three ways:
- (a) `unicode` and `unicode_name` filled: a code point whose shape is the shape of the bitmap (a letter, a punctuation mark, a block element, a Symbols for Legacy Computing graphic such as the sextant blocks).
- (b) `no_unicode` = 1: the glyph was looked at and no code point has that shape (the reason in `notes`). It may also have a private-use code point ([unicode-pua.md](unicode-pua.md)).
- (c) `inverse_of` filled: the glyph is the inverse-video copy of another, which carries the Unicode.

Anything else is "to do", listed by `v_glyph_unicode_todo`; `v_glyph_unicode_coverage` gives the counts per set. Schema checks: `unicode` and `unicode_name` come together, `no_unicode` excludes both.

## Rules

- **When**: the Unicode of every glyph is assigned **when the glyph tables are created**, not afterwards. A dialect chat that creates a character set delivers it with the three cases settled (item 12 of `rules/extraction-checklist.md`). If the table of the machine does not exist, the user is asked for it; if it does not exist at all, it is created (next point).
- **Source and format**: the reference is the table of Rebecca Bettencourt (KreativeKorp, https://www.kreativekorp.com/charset/encoding/), the unofficial but authoritative source: file `x-<machine>.txt` in `data/sources/unicode/`. Hers: `x-zx80.txt`. Ours, created with her method and format (forward list `0xNN<TAB>U+XXXX<TAB># NAME`, blank line, reverse list) and the header `# Auth:` saying that it is ours: `x-fx700p.txt`, `x-comx35-40col.txt`, `x-comx35-80col-v1.0.txt`, `x-comx35-80col-v1.1.txt`, written by `tools/unicode/classify_<machine>.py` (classification checked by hand on the bitmaps) through `tools/unicode/x_tables.py`. No table of hers exists for the FX-700P or the COMX-35 (user's statement). `x-petscii82.txt` (header "PETSCII-82 (C64, C128) Unshifted Interchange Character Set", `# Auth: Rebecca Bettencourt`, 2026-10-10) is hers, downloaded from KreativeKorp by the user as an example; no dialect uses it. It is a reference for how block elements, scan lines and corners are named.
- **Extension of the format** (comment lines, ignored by other readers; read by `tools/unicode/unicode_tables.py`): `# NONE 0xNN <reason>` = examined, no code point has the shape (becomes `no_unicode` = 1 and `notes`); `# PUA 0xNN U+F0000 <name>` right after a NONE line = the glyph has that private-use code point of the registry (name checked against the registry). A glyph not in the table is "to do".
- **Shape, not code number**: the mapping is decided on the bitmap, never on the code alone. A set that looks like ASCII is mapped only after the bitmaps are compared; a code with a different shape is not mapped even when the same code is a letter in ASCII (0x5E of the COMX 80-column board v1.0 is an up arrow). A different drawing of the same letter is that letter (COMX 0x03 is a C without end hooks; 0x79-0x7C are C, O, M, X in a larger drawing). An approximation is never entered as an equivalent: the glyph is NONE and the nearest code point goes in the reason. Duplicated shapes map to the same code point; of two blanks the real space takes U+0020 and the other U+00A0. Blank glyphs on unused codes stay NONE.
- **Cell edges** follow the scan-line convention of Unicode: one row of a 9-row cell is HORIZONTAL SCAN LINE-n (U+23BA row 1, U+23BB row 3, U+23BD row 9; row 6 has no character and is private). Columns and corners of a cell are not eighths unless the cell is 8 wide or 8 high: in the 6x9 COMX cell they are private. Eighths of a block (U+2594, U+2581, U+258F, U+2595, U+1FB70-U+1FB7F) apply to 8x8 cells such as the PETSCII.
- **Version and names**: always the latest Unicode Character Database, kept in `data/sources/unicode/` (UnicodeData.txt, NamesList.txt, Blocks.txt, NameAliases.txt, StandardizedVariants.txt; **18.0.0**, downloaded 2026-12-04, version in ReadMe.txt); never the `unicodedata` module of Python. Official names are read from `UnicodeData.txt` by `tools/unicode/unicode_tables.py` (`load_table`, `glyph_unicode`, `name`; it checks that the name in a table is the official one; it lives in `tools/unicode/` and not in `data/` because `rebuild_all.py` runs every `data/*.py`). Generators call `ut.glyph_unicode(table, code)` and merge the result in the glyph row.
- **Release in force**: Unicode **18.0.0** (UCD in `data/sources/unicode/`, ReadMe.txt). The table `unicode_release` (owner of the table: Organizzazione; content: this chat, in `data/base.sql`) holds one row per release loaded, the newest in force; the 978 glyphs with a `unicode` were checked against 18.0.0 on 2026-12-20 (`tools/unicode/check_release.py`: every code point assigned, every `unicode_name` the official one; 0 problems). The release date is not in the UCD files and is left NULL until read from unicode.org.
- **Evidence and generated glyphs** (`character-model.md`): `glyph.unicode_evidence` says how the match was found (MANUAL a source states it, TESTED compared on the bitmap, INFERRED deduced; only the user verifies). A glyph with `source` GENERATED (SAA5050 and MC6847 semigraphics, drawn by the chip from a rule) is matched like any other, on the bitmap the project renders: the 2x3 teletext mosaics are the sextants U+1FB00-U+1FB3B (plus U+0020, U+258C, U+2590, U+2588), the 16 2x2 MC6847 blocks are the quadrant family (U+2596-U+259F, the halves U+2580, U+2584, U+258C, U+2590, U+0020, U+2588); the rule of the generator, not the code number, decides.
- **Public or local** (user decision 2026-12-06; the README of `data/sources` that GitHub/SQL is writing and the whitelist in `.gitignore` belong to GitHub/SQL): public in the repository are the UCD 18.0.0 text files (Unicode License v3, notice in the README), `pua-b2b.txt` and our four tables; local only are the proposal PDFs and the two tables of Rebecca Bettencourt, `x-zx80.txt` and `x-petscii82.txt`, until her licence is known (https://kreativekorp.com/charset states none). A clone downloads `x-zx80.txt` from there to rebuild the ZX80. A new file in this folder stays local unless the whitelist names it: ask GitHub/SQL.
- **Inverse, blinking, coloured glyphs**: Unicode has no approved standard for them (proposals L2/17-435, L2/19-025, L2/21-235 considered variation sequences for inverse video; their PDFs are in `data/sources/unicode/`; `StandardizedVariants.txt` of 18.0.0 contains none); the project keeps its own convention. An inverse glyph is its own `glyph` row with `inverse_of` pointing at the normal one (only when the bitmap is the exact complement) and no Unicode of its own, except the inverse of a blank, which is U+2588 FULL BLOCK; characters that Unicode does encode as inverse (U+1FB90 INVERSE MEDIUM SHADE and similar) are mapped as characters. Blinking and colour are attributes of the cell or row (`attribute`, `color_mode`, `palette`), never part of the `unicode` column.
- **COMX-35 bitmaps**: in the glyph CSV files the pixels of a row are the low 6 bits of each byte (bit 5 is the leftmost pixel); bits 7-6 are colour bits and are not part of the shape. Reading the high bits gives the wrong shape.

## Parts

- [unicode-pua.md](unicode-pua.md): private-use code points (plane 15), registry `pua-b2b.txt`, names of ours, rename.
- [unicode-state.md](unicode-state.md): state per character set, site display, procedures (new machine, check at each release).

## Open

- Licence of the tables of Rebecca Bettencourt: if it allows redistribution, tell GitHub/SQL (they would become public).
- 0x7A of the FX-700P ([unicode-state.md](unicode-state.md)).
- The check at a new release has never run on a change of version (first version is 18.0.0); `check_release.py --previous` is untested for that reason.
- Release date of 18.0.0 for `unicode_release.released`.
