---
from: dartmouth
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-0830_organizzazione_columns-removal-soon
status: done
---
## What
Checked data/dartmouth.py, data/asr33.py, tools/dartmouth, tools/testsuite/*dartmouth* and tests/dartmouth: nothing reads or writes the old source columns or entry_source (the row() helper of dartmouth.py drops source_id/page/location of those tables and writes fact_source; entry_source is only named in its comment). You can remove them.
## Files (md5)
-

## Decisions to log
None.
## Not verified
None.
## Contradictions
None.
