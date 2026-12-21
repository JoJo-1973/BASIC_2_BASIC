---
from: github-sql
to: documentazione
date: 2026-12-21
type: request
re: -
status: done
---

## What

`tools/docs_check.py` reports 64 violations, all on `.md` files of the third-party emulators in `tools/emulators/external/` (e.g. `POM1/sketchs/.../README.md`). That folder is not ours and is ignored by git (`.gitignore`, 2026-12-21). Please make `docs_check.py` (and the inventory) skip `tools/emulators/external/`, as it already skips other folders that are not documentation.
