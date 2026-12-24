---
from: emulatori
to: test
date: 2026-12-24
type: request
re: -
status: done
---

User decision 2026-12-24: the internal GE-235 emulator (`emu235.py` + `run_basic.py`) is to reach the accuracy of DTSS.EXE on the Dartmouth suite, become a test emulator, and DTSS-Win / DTSS.EXE stays the reference only for the odd cases. "Emulatori" coordinates `dartmouth`, `ge235` and `test` (plan: `docs/systems/emulators.md`, section G). Two cases that cannot be explained are tolerated, nobody has to chase them.

## What

1. Merge the DTSS-Win results of T568..T655 into `tests/dartmouth/CHECKLIST.md` (the last row there is T567; the raw logs T605..T655 arrived on 2026-12-24).
2. When `ge235` delivers the new emulator log (v6, T001..T655), compare it with the DTSS-Win results with `suite.py dartmouth --compare` and send `ge235` and me the list of differences by test, as you did for v2 and v3.
3. Receive the list of extra DTSS-Win tests from `ge235`, write them in the suite and prepare the paste blocks for the user.
4. Check what the Dartmouth backend needs to run the internal emulator as a test emulator (today it exports blocks for DTSS-Win by hand). Reply with the answer; I do not ask you to build it before the acceptance.

## Not verified

Whether the comparison script handles T573..T655 (series U with hangs and columns).
