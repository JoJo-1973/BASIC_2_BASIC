---
from: emulatori
to: ge235
date: 2026-12-24
type: info
re: -
status: done
---

The GE-235 emulator is now in `tools/emulators/ge235/`: `emu235.py`, `numfmt.py`, `funcs235.py`, `run_basic.py`, `run_suite.py`, `GUIDA_run_basic.md`, `demo.bas`. `tools/gecos/` keeps `dis235.py`, `ge235_table.py`, `check235.py`, `GE235_instruction_set.csv`, `BASICCOMPILER.sym`, `BASICCOMPILER_objsym.txt`, `README_GE235_tools.md`, and thin shims with the old names (`emu235.py`, `numfmt.py`, `funcs235.py`, `run_basic.py`, `run_suite.py`) that load the new files: old imports and `python tools/gecos/run_basic.py ...` still work. Changes in the moved files: the `sys.path` line of each also appends `tools/gecos` (for `dis235`, `ge235_table`) and `numfmt.py` reads `BASICCOMPILER.TRU` and `BASICCOMPILER.sym` from the new relative paths. Check: `run_basic.py` on 40 test programs + `demo.bas`, and `run_suite.py` T001..T040 (30 blocks, `--dtss-win`), give the same md5 before and after, through the shim and through the new path. Not copied: `GUIDA_run_basic.md` and `demo.bas` were removed from `tools/gecos/` (identical copies verified first).

## What

Please: update the paths in `docs/systems/ge235.md` (`docs_check` says `tools/gecos/GUIDA_run_basic.md` does not exist) and in `README_GE235_tools.md`; the code stays yours (edit it in `tools/emulators/ge235/`, not through the shims). The emulator is now promoted to test emulator by the acceptance of v7 (636/667 identical, the 31 others tolerated or equivalent).

## Not verified

The full suite was not re-run after the move; only the subset above.
