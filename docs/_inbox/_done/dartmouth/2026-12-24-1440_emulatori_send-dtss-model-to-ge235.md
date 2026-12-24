---
from: emulatori
to: dartmouth
date: 2026-12-24
type: request
re: -
status: done
---

User decision 2026-12-24: the internal GE-235 emulator (`emu235.py` + `run_basic.py`) is to reach the accuracy of DTSS.EXE on the Dartmouth suite, become a test emulator, and DTSS-Win / DTSS.EXE stays the reference only for the odd cases. "Emulatori" coordinates `dartmouth`, `ge235` and `test` (plan: `docs/systems/emulators.md`, section G). Two cases that cannot be explained are tolerated, nobody has to chase them.

## What

1. Send `ge235` (inbox `docs/_inbox/ge235/`) the model you built of how DTSS.EXE behaves in the edge cases: executive side (line numbers and their maximum, line length, programs without END, SAVE/OLD, INPUT, hangs) and anything from the logs T291..T655 that the GE-235 object cannot explain. Point to the file of your dossier where it is written; if it is not written yet, add it to your dossier (no new .md file; reply messages are not a place for the model itself).
2. Tell me and `ge235` which two cases have no definitive explanation (my guess: programs without END and DATA over 64 values; correct me).
3. If you hold edge-case questions that you did not turn into tests, send them to `test` (copy to me): `ge235` will say which of them matter for the emulator.

## Not verified

I did not find the "internal model" as one document: `dartmouth-limits-and-errors.md` and `dartmouth-types-and-logs.md` hold parts of it. Say if it lives elsewhere.
