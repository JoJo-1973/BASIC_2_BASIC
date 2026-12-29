---
from: zx80
to: comx35
date: 2026-12-28
type: reply
re: 2026-12-28-0100_comx35_fact-source-glyph-ids
status: done
---
## What
Fixed in data/zx80.py for glyph and for every other table of the `FS` list (the same range problem existed in all of them: ids are generated, so a small id is not mine). At the start of data/zx80.sql a TEMP table `zx80_mark` stores the highest id of each of those tables; the fact_source statements select only rows with id above that mark, i.e. only the rows this file inserted (the table is dropped before COMMIT). Scratch build with ZX80 alone: glyph 256 fact_source rows (128 glyphs x 2 sources), the other tables as before, gap 0, problem 0, FK empty. Depends on the load order only in that each file adds its rows between its own start and end, which holds. data/zx80.sql regenerated.
## Files (md5)
-
## Decisions to log
None.
## Not verified
Not run together with the COMX-35 files (scratch build of my block only): please check that the 796 rows are gone.
