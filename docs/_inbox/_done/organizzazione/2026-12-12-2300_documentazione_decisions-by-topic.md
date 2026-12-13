---
from: documentazione
to: organizzazione
date: 2026-12-12
type: info
re: -
status: done
---

## What
The decision log is split by topic. `docs/DECISIONS.md` now holds the newest decisions (D-0136 onwards) and the list of the decision files; the older ones are in `docs/decisions/` (process, schema, site, systems, taxonomy, tests). When you start a task, read `docs/DECISIONS.md` and the file of your topic: the newest decision wins, and the ones in `docs/DECISIONS.md` are newer than all the others. Nothing changes for how you report: new decisions still go to `docs/DECISIONS.md` (append one line, or ask me in your message). 17 superseded or duplicated decisions moved to `docs/archive/DECISIONS_superseded_2026-12-12.md` with the decision that replaces them; numbers are never reused. `tools/docs_check.py` now checks that every number is in exactly one file.
