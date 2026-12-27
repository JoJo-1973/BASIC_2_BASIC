---
owner: chat "Unicode"
scope: fonts, documentation sheets and code mapping files generated for each character set: folder charsets/, file names, kinds of mapping
status: draft
last_review: 2026-12-23
cap: 15 KB
---

# Fonts, sheets and mapping files of the character sets

Entry file: [unicode.md](unicode.md). Decided by the user on 2026-12-23; generated so far: `zx80-rom`, `casio-lcd`, `asr33-us`, `asr33-uk`, `apple1` and the three COMX-35 40-column sets `comx35-40col-v1.00`, `comx35-40col-v1.01-v1.03`, `comx35-40col-v1.04` (2026-12-23).

## Units

- The unit is the **set** (a distinct `screen code -> bitmap`), not the machine: FX-700P, PB-100 and PC-4 share one folder. Revisions that redraw glyphs are sets of their own. Alternatives of a machine are separate sets (C64 run-time sets, ASR-33 US and UK).
- A **font** per set, indexed by Unicode (the private-use code points of `pua-b2b.txt` included, the inverse glyphs too: no separate inverse font). A **mapping** is a function code -> character of a space of codes; a set has one `glyph` mapping, one `screen` mapping and one `char` mapping per space of character codes (PETSCII, ASCII, ...).
- Exact tables: one bitmap per code point (a font cannot show two). An optional lossy table, `pua-b2b-approx.txt`, gives the nearest characters; the user chooses whether to apply it.

## Where

- Hand-checked classifications (input of the generators): `data/sources/unicode/x-<set>.txt` (public through the whitelist). The ZX80 one of ours is `x-zx80-b2b.txt`; `x-zx80.txt` is Rebecca Bettencourt's (local, never edited: it maps an inverse glyph to the same character as the normal one, so it is an approximation, not an exact table).
- Everything generated from the database: `charsets/<set>/`, one folder per set, never in `data/sources/` (not a source) and never in `site/` (regenerated). `charsets/` is public except the font files (D-0374, D-0379, `docs/rules/rights-and-licence.md`): the **local** files are `.ttf` and `.bdf` (they carry third-party glyph shapes; ignore lines in `.gitignore`, by GitHub/SQL); **public** are the sheet `.sheet.pdf` (it shows the shapes and carries the third-party notice) and the code mappings `.glyph.txt`, `.screen.txt`, `.char-<space>.txt` (tables of codes). Third-party material (tables of other authors, fonts or images made by others, ROM dumps) stays in `data/sources/`, local. Do not commit `charsets/` until GitHub/SQL confirms the ignore lines.

## Names

The folder and the prefix of every file are the slug of the set: lower case, hyphens, version as in the set name (`zx80-rom`, `casio-lcd`, `asr33-us`, `asr33-uk`, `apple1`, `comx35-40col-v1.00-pal`, `comx35-40col-v1.00-ntsc`, `comx35-40col-v1.01-v1.03-pal`, `comx35-40col-v1.01-v1.03-ntsc`, `comx35-40col-v1.04-pal`, `comx35-40col-v1.04-ntsc`, `comx35-80col-v1.0`, `comx35-80col-v1.1`). Files: `<slug>.ttf`, `<slug>.bdf`, `<slug>.sheet.pdf` (the documentation sheet is a PDF only; its layout is still to be discussed), `<slug>.glyph.txt` (glyph position -> Unicode), `<slug>.screen.txt` (screen code -> Unicode), `<slug>.char-<space>.txt` (character code -> Unicode: `char-petscii`, `char-ascii`, ...). Tables are in the mapping format of [unicode.md](unicode.md).

## Rules for the code mappings

- Generated from the database by composing `character_code.screen_code -> screen_code.glyph_code -> v_effective_glyph` (views `v_machine_character_code`, `v_machine_screen_code`, `v_machine_charset`).
- A character code with a real Unicode equivalent as a control (CR, LF, BEL, ESC) is mapped to it, with the name of the Consortium; control, token, unused and hardware-interpreted codes with no such equivalent have no line (the site shows no Unicode for them: that rule is the site's and does not change).
- The reverse direction is derived: the lowest code of a character is the canonical one.
- Colour and flash of the cell cannot be in a static font: they are written in the notes of the sheet. Teletype mosaics, contiguous and separated, are Unicode characters (U+1FB00-U+1FB3B, U+1CE51-U+1CE8F), no private-use code point.

## Builder

`python tools/charsets/build_charset.py <slug>` builds one set, `--all` every set (about 10 s); `rebuild_all.py` runs `--all` and `tools/unicode/check_release.py` after the database (a failure of either does not stop the rebuild; the output goes to `charsets/`, local, not committed).

`python tools/charsets/build_charset.py <slug> [--db basic2basic.db] [--out charsets] [--date YYYY-MM-DD]` (owner: chat "Unicode"; modules `build_charset.py`, `fontfiles.py`, `sheet.py`). Read-only on the database; the bitmaps, code points, screen and character codes all come from the database, nothing from a table file. A set is one entry of `SETS` (charset code, machine, title, family name, space of character codes, notice, notes of the sheet). Output is deterministic (same database, same bytes). Needs `fontTools` and `reportlab`.

- **Cell larger than the bitmap**: `cell=(w, h)` and `descent` in the entry of the set (the Casio LCD set: bitmap 5x7, cell 6x8, one empty row under the baseline); the baseline is the bottom of the bitmap, the advance is the cell width. A set that shares its glyphs with other charsets or machines lists them (`same_charsets`, `same_machines`) and the builder stops if they differ.
- **TTF**: one square per pixel (outline exact, no blur at a whole multiple of the cell height), em = cell height, baseline at the bottom of the cell, cmap with plane 15 (format 12). **BDF**: one bit per pixel, encoding = Unicode, `SPACING "C"`. A code point with two different bitmaps in a set stops the build.
- **Notice** in the font files (copyright and description of the TTF, comment lines of the BDF) and on the sheet (notes, "Rights"): the short form "BASIC 2 BASIC, derived from the ROM of the <machine>; rights not assessed." and the full third-party notice of `docs/rules/rights-and-licence.md`. The files that carry shapes: `.ttf`, `.bdf`, `.sheet.pdf`; the mapping files carry none.
- **Sheet** (PDF, landscape A4, vector, base-14 fonts): page 1 code chart (rows = high digit, columns = low digit, glyph drawn from the bitmap, code point under it, private-use code points tinted); list of the glyphs (code, glyph, code point, name, evidence, inverse of); last page notes (files, use of the fonts, private-use code points, evidence counts, rights, notes of the set). The layout is provisional.
- **Mappings**: `.glyph.txt` (glyph code), `.screen.txt` (screen code; a hardware-interpreted code is a NONE line), `.char-<space>.txt` (character code; the printable codes that show a glyph, plus the controls the user maps to a Unicode control: the ZX80 NEWLINE, code 118, is U+000D CARRIAGE RETURN (user decision 2026-12-23); tokens, unused codes and the other controls have no line).
- **Sets of a hardware module** (the ASR-33): the entry has `module_id` and `firmware_id` instead of `machine_id`; screen codes come from `screen_code.hardware_module_id`, character codes from `character_code.firmware_id`. The two ASR-33 sets are `asr33-us` (`ASR33`) and `asr33-uk` (`ASR33_UK`: the pound sign at code 36); the character space is `ascii1963`, codes 0-127, every control code 0-31 and 127 maps to the C0 control of the same number (user decision 2026-12-23: the terminal sends them all - CTRL, tape - and a machine, such as a future PDP, chooses which to accept; whether the terminal itself reacts to a code is in `character_code.kind`, not in the mapping). 0x60-0x7E have no line.
- **Glyphs wider than 8 pixels**: `glyph.bitmap` has ceil(width/8) bytes per row (the ASR-33: 24 pixels, 3 bytes); `fontfiles.rows_from_hex` reads them and the TTF, the BDF and the sheet use rows of `width` bits. The old sets give the same bytes as before (checked file by file). In the list of the sheet the glyph is scaled to the row height (24-pixel glyphs: 0.75 pt per pixel).

The option `glyph_only` of an entry skips `.screen.txt` and `.char-*.txt` for a set whose screen codes and character codes are not in the database yet (the COMX-35 80 columns); `rows=N` keeps the first N rows of the bitmap (the COMX-35 NTSC sets).

## Open

- Layout of the sheet (provisional); formats beyond TTF and BDF; names of the Commodore sets and of the C128 localisations.

The sets, their rules and their open items are in [unicode-charsets-sets.md](unicode-charsets-sets.md).
