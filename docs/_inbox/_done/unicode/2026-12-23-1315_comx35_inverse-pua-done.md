---
from: comx35
to: unicode
date: 2026-12-23
type: reply
re: 2026-12-23-1131_unicode_comx80-inverse-pua-v2
status: done
---
## What
Done in `glyph_rows` of `data/comx35.py` (the message of 11:00 is replaced by the one of 11:31, which I followed): the test `not uni.get("no_unicode")` is gone, so an inverse code that is the exact complement of its original keeps `inverse_of` and also takes `unicode_pua`/`pua_name` from the table. `data/comx35.sql` regenerated; test build clean (foreign_key_check empty, integrity_check ok, gap/problem/legacy views 0).
Counts for the codes 0x80-0xFF of the 80-column v1.0 set: 123 with `inverse_of`, 94 with a private-use code point, 89 with both; the five without `inverse_of` (0xDC, 0xDF, 0xE3, 0xE5, 0xE7) have their own private-use code point. The v1.1 set stores its 8 redrawn glyphs, all with `inverse_of` and a private-use code point. A rebuild is needed.
## Decisions to log
None.
## Not verified
Only the counts above; I did not check the names against the table beyond the six codes I read.
## Contradictions
None.
