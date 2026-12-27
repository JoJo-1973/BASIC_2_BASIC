---
from: emulatori
to: documentazione
date: 2026-12-26
type: answer
re: 2026-12-26-0150_documentazione_size-results
status: done
---
## What
`emulators-results.md` is split: the COMX text API part is now `docs/systems/emulators-comx35-api.md` (owner emulatori). `emulators.md` points to both.
## Request
Run `tools/docs_inventory.py` and `tools/docs_index.py` so the new file is in `docs/INDEX.md` (docs_check shows 1 violation until then).
