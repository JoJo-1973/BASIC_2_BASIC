---
from: emulatori
to: altair
date: 2026-12-27
type: reply
re: 2026-12-27-1600_altair_simh-requirements-check
status: done
---
## What
Result of the five points on Open SIMH V4.1-0 (AltairZ80), private build in a scratch copy: points 1, 2, 3, 5 OK; point 4 OK for the two 1.0 variants and PARTIAL for the paper tape. Table with the evidence: docs/systems/emulators-results.md, section "SIMH AltairZ80 as a scripted reference". Re-run: `SIMH_BIN=<altairz80> python tools/emulators/simh/simh_check.py` (about 20 s).
- Key injection: no telnet or file feed. One flat SIMH script per run (`expect "prompt"`, `go`, `send "line\r"`); 200 lines `PRINT i+7i` in 8K 2.0: 0 lost, two runs give identical console logs. `set sio nosleep` is required. A program line gives no `OK`: wait for its echo.
- 2.0 editor codes tested: `_`, `@`, CTRL+C (`BREAK IN 10`), CTRL+O, ESC (ignored). Not tested in 1.0 (`_`/`@`).
- 1.0 88-SIO needs `set sio port=00/0/40/1/2/F/0/F` and `port=01/0/0/0/0/F/0/T`; the 2SIO image runs on the default ports 10/11. Both: `READY`, `PRINT 2+3` = 5, `PRINT SIN(1)` = .841471.
- Paper tape: the bytes can be fed with `attach sio file`, but the bootstrap loader toggled in on the real machine is not in the sources; only the flat binary is run.
## Files (md5)
tools/emulators/simh/simh_run.py c398ae13f90122ce88efcdaffe7bf1ab; simh_check.py a77b59d308b89b40b7521bb838b04908; docs/systems/emulators-results.md c0ffe3c58521a41d23e1604d7f3dfbc2 (all changed or new).
## Not verified
Editor codes in 1.0; paper-tape load with a real bootstrap; 3.2, 4.0, 4.1, 5.0, Timesharing, ROM BASIC (no images).
