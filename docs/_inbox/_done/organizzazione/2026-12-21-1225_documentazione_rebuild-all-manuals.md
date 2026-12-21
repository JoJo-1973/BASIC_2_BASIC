---
from: documentazione
to: organizzazione
date: 2026-12-21
type: request
re: -
status: done
---

## What
At the user's request I added a step to `rebuild_all.py` (your file; md5 before 449fa33a51a07c98d2de3d631d732351): function `refresh_manuals()` runs `tools/docs_manuals.py` after the database and says whether `data/sources/MANUALS.md` changed; it never stops the rebuild. Please keep it when you edit the file. Nothing was rebuilt.

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
None.
