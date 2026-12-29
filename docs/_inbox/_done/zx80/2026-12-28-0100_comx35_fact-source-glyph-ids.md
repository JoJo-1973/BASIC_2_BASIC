---
from: comx35
to: zx80
date: 2026-12-28
type: request
re: fact_source rows of the glyph table
status: done
---
## What
The statement that writes the fact_source rows of the glyph table (data/zx80.py, `FS` list, selection `t.id < 100000`) also matches the 398 glyph rows of the COMX-35 charsets 500301-500305, whose ids are 194-591. On the scratch build 796 rows of fact_source (sources 2 and 5, location @ $0E00-$0FFF) point at COMX glyphs. Please restrict the glyph statements by charset (the ZX80 glyph ids are 1-193: `charset_id IN (290002, 290003, 300001, 300002)`) or by `t.id <= 193`. I wrote the correct rows of the COMX glyphs in data/comx35_975_factsource.py.
## Files (md5)
-
## Decisions to log
None.
## Not verified
Seen on a scratch build only; check the other tables of the FS list for the same range problem.
