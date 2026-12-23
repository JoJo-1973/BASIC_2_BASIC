---
from: unicode
to: documentazione
date: 2026-12-23
type: report
re: -
status: done
---

## What
Decisions of the user on the character-set fonts and mapping tables (study in progress; no font built yet), and their first implementation in the tables.

## Files
- `tools/unicode/x_tables.py`, `unicode_tables.py`, `classify_comx35.py` (changed); `tools/unicode/pua_approx.py` (new)
- `data/sources/unicode/pua-b2b.txt` (md5 9616050a9decfe9a3c8163ed5e2e80f0), `pua-b2b-approx.txt` (new, 3f068c9fbdc0b726ef2a0cba4a894808), `x-fx700p.txt` (c07b5f4d50df79d7af9b6306d304749d), `x-comx35-40col.txt` (b84ea07b1270e6ebb164190c26ef69bc), `x-comx35-80col-v1.0.txt` (904f26185fd27d850f1e13b2b0ceae9a), `x-comx35-80col-v1.1.txt` (f40e21e310228a4f4b1f6b9a412c562c)
- `docs/schema/unicode.md` (4e5c922e3cf43169b1ec780340d96a94), `unicode-pua.md` (8d434f5138dd6cb4917479003aee67a3), `unicode-state.md` (60c4d5e4ebdac0b7ba9ad839c0164e4e)
The database is NOT rebuilt: a rebuild is needed (names of U+F0007-U+F000A changed, five COMX glyphs now private-use).

## Decisions to log
- 2026-12-23, user: a font is made per distinct `screen code -> bitmap`, a mapping per (space of codes, function code -> character): ZX80 1 mapping 1 font, FX-700P 1/1, ASR-33 2/2 (US, UK), Apple-1 1/1, COMX-35 40 columns 1 mapping 3 fonts (V1.00, V1.01-V1.03, V1.04), COMX-35 80 columns 2/2 (v1.0 has an arrow at 0x5E, v1.1 a caret). A font can have several mappings (glyph index, screen code, character code, e.g. PETSCII); the font itself is indexed by Unicode.
- 2026-12-23, user: two levels of tables: the exact one (one drawing per code point, from which a font is made; replaces the part of D-0050 that said a different drawing of the same letter is that letter) and an optional approximation table (`pua-b2b-approx.txt`) that maps private-use code points to the nearest characters; the user chooses whether to apply it.
- 2026-12-23, user: COMX 40-column 0x03 (C without end hooks) and the logo pieces get private-use code points: 0x74-0x77 `B2B COMX SMALL LOGO PIECE 1-4` (U+F0007-U+F000A, renamed), 0x79-0x7C `B2B COMX LARGE LOGO PIECE 1-4` (U+F0013-U+F0016), 0x03 `B2B LATIN CAPITAL LETTER C WITHOUT HOOKS` (U+F0012); the approximation table gives C, O, M, X and C.
- 2026-12-23, user: the table format is the official one: mapping tables of the Unicode Consortium (Format A) with the header fields of the draft L2/99-326, `0xNN<TAB>0xXXXX<TAB># NAME`, no reverse list, private-use code points as ordinary mapping lines after the `# NONE` line.
- 2026-12-23, user: inverse glyphs: a complement that is an existing character takes it, otherwise a private-use code point `B2B INVERSE <original name>` (needs a schema change, requested from Organizzazione; not implemented).
- 2026-12-23, user: Teletext contiguous and separated mosaics are Unicode characters (U+1FB00-U+1FB3B sextants; separated sextants U+1CE51-U+1CE8F, separated quadrants U+1CC21-; UCD 18.0.0 checked), no private-use code point; colour and flash cannot be in a static font and are documented in the notes of the set.

## Not verified
Whether a later version of L2/99-326 exists. Formats and publication of the fonts (TTF, BDF), public or local, owner of the output folder: not decided yet.

## Contradictions
D-0050 (a different drawing of the same letter is that letter) is superseded by the second decision above.
