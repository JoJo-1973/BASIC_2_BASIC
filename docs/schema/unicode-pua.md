---
owner: chat "Unicode"
scope: private-use code points of the project: plane 15, glyph.unicode_pua and pua_name, registry pua-b2b.txt, names, rename
status: current
last_review: 2026-12-20
cap: 15 KB
---

# Private-use code points

Entry file: [unicode.md](unicode.md).

A glyph with `no_unicode` = 1 may get a code point of ours in the Private Use Area: `unicode_pua` (one character, plane 15 only: U+F0000-U+FFFFD; the BMP area and plane 16 are not used) and `pua_name` (our own name). `no_unicode` keeps its meaning ("no *standard* code point has this shape"), so such a glyph still has `no_unicode` = 1. Schema checks: `unicode_pua` and `pua_name` come together; `unicode_pua` requires `no_unicode` = 1 and excludes `unicode` and `unicode_name` (an inverse glyph may have `inverse_of` and a private-use code point). Views: `v_glyph_unicode_coverage.with_pua` (a subset of `no_equivalent`); `v_effective_glyph` and `v_character` expose `no_unicode`, `unicode_pua`, `pua_name`. Never present a private-use code point as a Unicode character.

- **Registry**: `data/sources/unicode/pua-b2b.txt`, written only by `tools/unicode/pua_registry.py` (`assign`), line `U+F0000<TAB>NAME<TAB>WxH<TAB>rows in hex<TAB># note`. A code point once assigned is never reassigned, moved or reused; **the same bitmap (same width, height and pixels) gets the same code point on every machine and set**; a name is unique. Allocation is the next free code point, so on an empty registry run `classify_fx700p.py` before `classify_comx35.py` (the FX-700P takes U+F0000). **Exception, the video-inverse glyphs** (user decision 2026-12-23): a name `B2B INVERSE <official name of the original>` stands for the *meaning* (the original character in video-inverse), shared by every set that has it; each set (each font) draws it its own way, as a character is drawn by each font, and the key is the name, not the bitmap (the registry keeps the first bitmap seen). Inside one set a code point still has one drawing. A glyph with stray pixels (COMX 80-column v1.0) has the code point of the exact inverse. `pua_approx.py` gives such a name the character of the original.
- **Names** are ours, prefix `B2B`, and follow the Unicode pattern of the family: `B2B UPPER EIGHT NINTHS BLOCK` (as UPPER SEVEN EIGHTHS BLOCK), `B2B HORIZONTAL SCAN LINE-6` (as U+23BA-U+23BD), `B2B RIGHT ONE SIXTH BLOCK`, `B2B LEFT ONE SIXTH AND UPPER ONE NINTH BLOCK` (as U+1FB7D, with sixths and ninths of the 6x9 cell). Pictograms are named by what they show (`B2B SPACESHIP`, `B2B AIRLINER LEFT PART 1`, `B2B COMX SMALL LOGO PIECE 1`, `B2B COMX LARGE LOGO PIECE 1`). Names may be changed until the first public release of the site; code points never.
- **Rename**: edit the name in `pua-b2b.txt`, rerun the two `classify_*.py` (they rewrite the private-use mapping lines from the registry), rebuild the database (the user's step). There is no rename function on purpose; add one (it keeps the former name in the note) before the site goes public if needed.

