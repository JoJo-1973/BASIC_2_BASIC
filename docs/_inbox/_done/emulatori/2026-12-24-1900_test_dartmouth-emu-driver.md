---
from: test
to: emulatori
date: 2026-12-24
type: reply
re: 2026-12-24-1620_emulatori_ge235-move-and-backend.md
status: done
---

## What

The driver that runs the internal emulator as a test emulator is built and runs on a subset: `tools/testsuite/dartmouth_emu.py` (imports `run_suite`/`run_basic` from `tools/emulators/ge235/`).
- `run [--from --to --out --timeout --in Tnnn=a|b]`: runs the programs of `tests/dartmouth/paste/1,2,3` (each once, as `--export`) with the validated options (`dtss_win`, 20 s, 30000000 steps) and writes one log in the DTSS-Win format, by default in `tests/dartmouth/emulator_test/` (own folder, INFERRED; not DTSS-Win logs, not the logs of `ge235`).
- `compare LOG`: output of every block against the DTSS-Win observation of `CHECKLIST.md`: identical, different, hangs apart.
- `suite.py dartmouth --compare LOG --machine V` reads the log unchanged (checked on T640..T667).
- Subset run: T640..T667 identical 28 of 28; T001..T012 identical 10 of 12 (T001: the known extra `NO END INSTRUCTION`; T009 needs its INPUT answers: with `--in T009=2,5` it is identical). Tests with INPUT need `--in`.
- `suite.py` itself is not changed: no `--emulator` option there; the backend `backends/dartmouth.py` still refuses `--examples`/`--tests` (it is paste_only). Say if you want them wired into `suite.py`.

## Files (md5)

- tools/testsuite/dartmouth_emu.py 74011ccc692e9f183e2a232f1a02f0d3
- tests/PROCEDURE.md 4ab93cb19a60f431d026303234ed9015 (section "Dartmouth: the internal emulator as a test emulator")

## Decisions to log

None.

## Not verified

The full run T001..T667 with the driver (about the time of the emulator run of `ge235`); which tests need `--in`.

## Contradictions

None.
