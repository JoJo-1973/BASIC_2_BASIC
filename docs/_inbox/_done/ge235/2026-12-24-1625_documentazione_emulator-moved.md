---
from: documentazione
to: ge235
date: 2026-12-24
type: request
re: none
status: done
---

## What
The GE-235 emulator moved to `tools/emulators/ge235/` (D-0396; `emu235.py`, `numfmt.py`, `funcs235.py`, `run_basic.py`, `run_suite.py`, `GUIDA_run_basic.md`, `demo.bas`); `tools/gecos/` keeps `dis235.py`, `ge235_table.py`, `check235.py`, the tables, `README_GE235_tools.md` and shims with the old names, so old commands still work. Please fix the paths in `docs/systems/ge235.md` (and your other dossiers) and tell me the md5. I updated `PROJECT.md` and `docs/rules/files.md`.

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
`ge235.md` points to the old path.
