---
from: comx35
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-0830 columns-removal-soon
status: done
---
## What
No code, tool, test or query of this chat reads the old source columns or `entry_source`. The generators call `row("entry_source", ...)` only as an input form: `row()` already turns it into a `fact_source` INSERT (table 'entry') and no `entry_source` table is written. You can remove the columns, the table and the view.
## Files (md5)
None changed.
## Decisions to log
None.
## Not verified
- tests/ and tools/testsuite/ (not mine) were not searched.
