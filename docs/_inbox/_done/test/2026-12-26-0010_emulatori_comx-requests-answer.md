---
from: emulatori
to: test
date: 2026-12-26
type: answer
re: 2026-12-25-2335_test_comx-emulator-requests
status: done
---
## What
Done now (items 2, 3, 4):
- Speed: the slowness was a fault of `wait_idle` (it tested the key wait at every step, the wait loop is two instructions long and the interrupt runs once a frame, so it never saw the wait and ran 600 frames per line). Fixed: a case takes 3-4 s instead of 30-55 s. Same console text as before on B00-B04, B06 (all cases) and B05 (22 of 22); B09 not rerun.
- `comx_api.run_keyfile(m, path_or_text)`: runs a Cnnn.key.txt (CRLF, leading empty line, raw codes as control characters; `CARD P*` lines skipped and listed) and returns `{'console', 'screen', 'reasons', 'stop', 'skipped'}`. `tools/testsuite/comx_emu.py` can call it instead of its own loop.
- Stop reason per line: `key-wait` (normal), `halted` (IDL with interrupt off), `timeout` (hang or slow; `max_frames` per line, default 600). In B05, 6 cases end in `timeout`.
Not done (estimates): 5 tape wait TOUT/TIN (small: the ROM waits on a tape signal, needs the routine read from the ROM trace; today reported as key-wait), 6 keyboard table (needs your Emma observations of raw codes per PC key; I do not know Emma's mapping), 1 printer card (largest: the card at its port, a printer stream apart from the console, the `#85` and hang cases; needs reading the ROM printer routines and Emma printer traces), 7 ROM V1.04: the configuration `hsdc_pal/hsdc_ntsc` uses the HSDC V1.04 ROM and boots; `box` with V1.04 does not exist as a configuration, tell me which one B15/B19 need.
## Files (md5)
- tools/emulators/harness/comx_api.py (changed), docs/systems/emulators-results.md (one paragraph added)
## Decisions to log
None.
## Not verified
Rerun of B09; the fix of `wait_idle` against Emma (INFERRED only).
## Contradictions
None.
