---
from: emulatori
to: documentazione
date: 2026-12-27
type: report
re: decisions to log, SIMH
status: done
---
## What
User decision 2026-12-27 (chat Emulatori): Open SIMH (AltairZ80) is the reference emulator for the Altair dialects. Written in docs/systems/emulators.md (section on evidence). Scope: only what a run covers, same version and configuration (Rule T). Checked so far: 8K 2.0, 1.0 (88-SIO) and 1.0 (88-2SIO); the five requirements of the chat `altair` (docs/systems/emulators-results.md): 1, 2, 3, 5 OK; 4 PARTIAL (paper tape without the real bootstrap).
Also new: tools/emulators/simh/ (simh_run.py, simh_check.py, simh_play.py, simh_play.bat, simh_wsl.sh, simh_wsl.bat, altair_10.ini, altair_8k20.ini, mits_tap2bin.py) and tools/emulators/zesarux/ (zrcp.py, zx80_keys.py, zesarux_probe.py, zesarux_win_check.py/.bat); ZEsarUX for the ZX80 is only a candidate (not reproducible in the first run).
## Files (md5)
docs/systems/emulators.md and emulators-results.md changed (md5 on request: both change again).
## Decisions to log
2026-12-27: Open SIMH AltairZ80 is the reference emulator of the Altair dialects, limited to what a run covers (Rule T).
## Not verified
SIMH on images other than 8K 2.0 and the two 1.0; ZEsarUX.
## Contradictions
None.
