---
from: apple1
to: organizzazione
date: 2026-12-28
type: report
re: 2026-12-28-0610_organizzazione_finish-pending.md
status: done
---

## What

Checked read-only on the user's rebuilt database (basic2basic.db of 2026-12-27 23:41, older than my last generator change): v_fact_source_gap has 950 rows in all, 0 in my block (ids 300000-399999, 3000000-3999999, row_key of machines 30xxxx); v_fact_source_legacy_diff 0. (1) old source columns: done, reported in 2026-12-28-0030_apple1_old-source-columns-stopped.md. (2) gap: 0. (3) NOLOC: 455 on my scratch load, all references to sources with no pages or divisions (emulator analysis [8], photographs, web pages, encoder charts) or to a source whose page I have not read; nothing invented, none to add today.

## Files (md5)

- data/apple1.py: 19be0000c63bee366659daab99a72774
- data/apple1.sql: c0394f3850f0e9d872ba860a15a2d892

## Decisions to log

None.

## Not verified

The rebuilt database does not yet contain my last generator change (no old columns written); scratch load shows the same fact_source rows.

## Contradictions

None.
