---
owner: chat "Unicode"
scope: Unicode of the glyphs: state per character set, site display, procedures (new machine, check at each release)
status: current
last_review: 2026-12-20
cap: 15 KB
---

# Unicode: state and procedures

Entry file: [unicode.md](unicode.md).

## State (database of 2026-12-06, `v_glyph_unicode_coverage`)

`v_glyph_unicode_todo` is empty: every glyph is settled. 20 glyph rows have a private-use code point: 18 distinct code points (the FX-700P glyph is shared by its three machines).
- ZX80: 128 glyphs (64 characters and 64 video-inverse copies). Exact table `x-zx80-b2b.txt` (2026-12-23): 75 with a Unicode character, 53 inverse copies with a private-use code point `B2B INVERSE <name>`; the table of Rebecca Bettencourt maps the inverse codes to the normal characters and is the approximation. The database of 2026-12-23 still has 53 inverse copies with no Unicode until the generator `data/zx80.py` reads the new table (message to the ZX80 chat).
- FX-700P (three machines): 128 each, 113 with Unicode, 15 without, 1 with a private code point (0x1E, a small capital E with a minus). The 14 other NONE codes are blank (0x3A-0x3F, 0x5A-0x5B, 0x7A-0x7F). Open: 0x7A is a backslash in `bas2fx70.c` but blank in the image of the glyphs; recorded in `OPEN_QUESTIONS` of `data/fx700p.py`; needs the real machine or its ROM.
- Teletype ASR-33 (US, three machines) and UK print head (the pound sign): all mapped. Apple-1 and Replica 1: 64 each, all mapped.
- COMX-35: 40-column ROM V1.00 128 glyphs (tables of 2026-12-23: 101 with Unicode, 27 without, 22 with a private code point, 5 blank; the database still has 106/22/17 until the next rebuild); 80-column board v1.0 and v1.1 256 each (tables of 2026-12-23: 129 with Unicode, 94 inverse copies with a private-use code point `B2B INVERSE <name>` (shared with the ZX80 where the meaning is the same), 33 blank on control codes; the database still has the older split until the next rebuild); smaller sets for ROM V1.01-V1.04 and board v1.1. The generator `data/comx35.py` reads the three `x-comx35-*.txt` tables and merges `unicode_pua` and `pua_name`.

## Site display

- Tooltip of a glyph in the character tables: `no_unicode = 1` says "no Unicode equivalent" followed by its notes; a private code point is written `U+Fxxxx` with its name, apart from `unicode`, with the note "project private-use code point, not a Unicode character". The character itself is never drawn (no font has it).
- Machine page, section "Unicode coverage of the character sets" (anchor `#unicode`): per set glyphs / with Unicode / no equivalent / of which with a private code point / inverse copies / to do, from `v_glyph_unicode_coverage`.

## Procedures

- **New machine**: create `x-<machine>.txt` with `classify_<machine>.py` at the time the glyphs are created; shapes with no code point become NONE with the reason; give a private code point only when the user decides (registry rules in [unicode-pua.md](unicode-pua.md)).
- **Check at each release** (Unicode publishes in September; run it once a year, in the autumn): (1) keep the old `UnicodeData.txt` in a temporary folder, replace the files in `data/sources/unicode/` (GitHub/SQL manages the folder: tell them) and update the version in this file; (2) `python tools/unicode/check_release.py --previous <old folder>` lists the glyphs whose code point is no longer assigned or whose name is not the official one, the names changed and the characters added; (3) compare by shape every glyph with `no_unicode = 1` (and every private glyph, `unicode_pua`) with the added characters and look in `Blocks.txt` and `StandardizedVariants.txt` for new blocks and variation sequences (inverse video); a match changes the table `x-<machine>.txt` (a NONE line becomes a code point, its PUA stays in the registry, never reassigned) and the generators, the check is reported to the user; (4) deprecated characters: `check_release.py` reads the Deprecated property of `PropList.txt` (in the folder, 18.0.0: the user downloads it with the other UCD files); (5) add the row of the new release to `unicode_release` in `data/base.sql` with `checked_on`; (6) report to Organizzazione and Documentazione; the user runs the rebuild.
- **Tables or registry changed**: the database needs a rebuild (the user runs `python rebuild_all.py` with the database disconnected from Letos); chats do not rebuild.
- **Shared-file protocol** for every write (`rules/shared-files.md`).

