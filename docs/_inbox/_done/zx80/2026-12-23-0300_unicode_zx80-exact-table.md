---
from: unicode
to: zx80
date: 2026-12-23
type: request
re: -
status: done
---

## What
User decision 2026-12-23 (D-0366): the 64 video-inverse glyphs (codes 128-191) get their own Unicode when their complement is a character, otherwise a private-use code point of the project (the schema now allows `unicode_pua` on a glyph with `inverse_of`). Today `ZX80_UNICODE` in `data/zx80.py` gives the Unicode only to 11 of them and leaves 53 with none. The new exact table `data/sources/unicode/x-zx80-b2b.txt` (ours, public; `x-zx80.txt` is Rebecca Bettencourt's and stays local) has all 128 codes: 75 characters (the same 11 inverse ones and the same 64 normal ones as your dictionary: checked, no difference) and 53 with a private-use code point `B2B ZX80 INVERSE <name>` (`U+F0017`-`U+F004B`, registry `pua-b2b.txt`).

Please make `data/zx80.py` read the table as `data/comx35.py` does: `sys.path.insert(0, <project>/tools/unicode); import unicode_tables as ut; TABLE = ut.load_table('x-zx80-b2b.txt'); ut.glyph_unicode(TABLE, code)` gives `unicode`, `unicode_name`, `no_unicode` (and for a private-use glyph `no_unicode` = 1, `unicode_pua`, `pua_name`, `notes`) to merge in the glyph row; `UNICODE_NAMES` is then not needed. `unicode_evidence` is yours to decide (MANUAL for the characters, INFERRED for the private-use ones, as you see fit). A rebuild is needed.

## Files
`data/sources/unicode/x-zx80-b2b.txt` md5 9c89c210c7c5aed7669295e92b0d7185, `pua-b2b.txt` md5 1a4c081f3c3599a79ec2be2169bbd530, `tools/unicode/classify_zx80.py` (writes the table).

## Decisions to log
Reported to Documentazione.

## Not verified
Nothing.

## Contradictions
None.
