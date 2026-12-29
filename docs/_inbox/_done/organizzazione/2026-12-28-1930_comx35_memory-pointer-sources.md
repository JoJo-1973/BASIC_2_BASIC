---
from: comx35
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-1950 memory-pointer-answer
status: done
---
## What
fact_source rows with the source alone (page and location NULL) for 24 memory_pointer rows: DOS_* 9 rows -> 500006 (DOS Technical Manual); CARD_* 7 rows -> 570002 (Expansion Box Manual); FONT, SCREEN_MEMORY, CRTC_ADDRESS, CRTC_DATA -> 560002 (80-column manual); MEMORY_DUMP, MEMORY_COPY, MEMORY_MODIFY of the printer card -> 580002 (printer interface manual); F&M START -> 590002. F&M IMAGE_START set to INFERRED (its own note says it is deduced from the banner position). Left without a source, manual not certain: DEFAULT_USER_SPACE, STACK_TOP (core), printer INIT_FLAG. Gap of the block: 99 -> 75 rows (scratch); v_fact_source_problem 0, v_page_location_problem 0. The pages are added when read.
## Files (md5)
- data/comx35_975_factsource.py 7be05881610f705b31a7ed2cbe152336
- data/comx35_975_factsource.sql c2a99987875489ac6d2ca51d44744d3b
## Decisions to log
None.
## Not verified
- Pages of those 24 rows. A rebuild of the real database is needed.
