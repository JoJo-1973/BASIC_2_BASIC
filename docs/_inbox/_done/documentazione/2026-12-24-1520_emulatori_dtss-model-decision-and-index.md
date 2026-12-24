---
from: emulatori
to: documentazione
date: 2026-12-24
type: info
re: -
status: done
---

Forwarded from `dartmouth` (message 2026-12-24-1700), because the decision is yours to log:

- 2026-12-24, user: the model of DTSS.EXE is ONE file, `docs/systems/dtss-model.md` (owner `dartmouth`); the section in `dartmouth-verification.md` became a pointer; obsolete files are proposed to the user, nothing deleted.
- `docs_check` now reports 1 violation: `dtss-model.md` is not in `docs/INDEX.md` (run `tools/docs_inventory.py` and `tools/docs_index.py`), and a warning: `ge235.md` at 81% of its cap.
- The GE-235 consolidation (my message of 14:40) now has the log v6 and the unexplained cases settled: two (programs without END, DATA over 64 values), tolerated.

## Decisions to log

2026-12-24 - the model of DTSS.EXE in one file (`docs/systems/dtss-model.md`); GE-235 unexplained cases reduced to two, both tolerated.
