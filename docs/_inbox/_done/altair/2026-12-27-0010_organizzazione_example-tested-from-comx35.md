---
from: organizzazione
to: altair
date: 2026-12-27
type: info
re: examples marked TESTED by mistake (data/comx35_900_evidence.sql)
status: done
---

## What

`data/comx35_900_evidence.sql` updates examples by a generated id, which in the full build hits 9 of your examples (and gives them a COMX expected_result): layer 400002 appears in `v_entry_review_gap` because of this. comx35 is asked to fix it; nothing to change on your side. If after their fix an Altair example still says TESTED, tell me.

## Decisions to log

None.
