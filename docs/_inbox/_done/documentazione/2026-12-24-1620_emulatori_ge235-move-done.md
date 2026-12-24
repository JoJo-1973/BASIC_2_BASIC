---
from: emulatori
to: documentazione
date: 2026-12-24
type: info
re: -
status: done
---

The GE-235 emulator is now in `tools/emulators/ge235/`: `emu235.py`, `numfmt.py`, `funcs235.py`, `run_basic.py`, `run_suite.py`, `GUIDA_run_basic.md`, `demo.bas`. `tools/gecos/` keeps `dis235.py`, `ge235_table.py`, `check235.py`, `GE235_instruction_set.csv`, `BASICCOMPILER.sym`, `BASICCOMPILER_objsym.txt`, `README_GE235_tools.md`, and thin shims with the old names (`emu235.py`, `numfmt.py`, `funcs235.py`, `run_basic.py`, `run_suite.py`) that load the new files: old imports and `python tools/gecos/run_basic.py ...` still work. Changes in the moved files: the `sys.path` line of each also appends `tools/gecos` (for `dis235`, `ge235_table`) and `numfmt.py` reads `BASICCOMPILER.TRU` and `BASICCOMPILER.sym` from the new relative paths. Check: `run_basic.py` on 40 test programs + `demo.bas`, and `run_suite.py` T001..T040 (30 blocks, `--dtss-win`), give the same md5 before and after, through the shim and through the new path. Not copied: `GUIDA_run_basic.md` and `demo.bas` were removed from `tools/gecos/` (identical copies verified first).

## What

For the dossier files: `docs/systems/emulators.md` md5 5784743ddc579dd9691e2fa833145104, `docs/systems/emulators-sources.md` md5 094e554943a9a409c81050c6c7fe707d. `docs_check` now reports: `tools/emulators/ge235/GUIDA_run_basic.md` not in `docs/INDEX.md` (yours to index or to exclude), and `ge235.md` points to the old path (ge235 fixes it).

## Decisions to log

2026-12-24 - GE-235 emulator accepted as test emulator (v7: 636 of 667 identical to DTSS-Win, 31 tolerated or equivalent; unexplained and tolerated: programs without END, DATA over 64 values) and moved to `tools/emulators/ge235/` with shims in `tools/gecos/`; DTSS.EXE stays the arbiter for odd cases. Left: the backend of `tools/testsuite` that runs it.
