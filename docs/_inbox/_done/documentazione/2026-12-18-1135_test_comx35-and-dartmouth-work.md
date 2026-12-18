---
from: test
to: documentazione
date: 2026-12-18
type: info
re: -
status: done
---

## What

Report of the chat "Test e verifica esempi" (17-18/12/2026): COMX-35 automation on Emma 02 and the Dartmouth logs T291..T567.

**COMX-35 (TESTED by the user on Emma 02, box with the parallel printer card).**
- Emma 02 is driven from the command line (`-p -c=comx -x=<xml>`) with an XML per case: `<keyfile>`, `<printer>` (file `printout.txt`), `<videodump>`; the run script `RUN_ALL.ps1` (written by `suite.py comx35 --export`) works on a private copy of the Emma folder, reads the printer file while Emma runs, takes the screenshot with F5 sent to the `MC6845` window, stops only its own process. Seven cases C001..C007 (`tests/comx35/tests.json`).
- Printer: `CARD P2` (text only) / `CARD P4` (printer and TV) turn the printer on, `CARD P1` off; `POUT` is not a keyword of the box ROM (`ERR CODE 21`), on the bare machine it gives `ERR CODE 62`. The printer file has CR line ends and echoes every key typed after `CARD P2`.
- After an error that resets the emulation (RUN of `10 POUT`, and `CALL (@C050)`), the banner waits for a key: the first keys are lost, the printer is off, and Emma opens `printout.1.txt` for what follows; 4 blank lines absorb the loss.
- Printer not ready (probe 7, C006/C007): `<DEVICE BUSY OR OFF>`, after a key `ERR CODE 248` on the first and on the second call, with both `printer.bin` and `f&m.printer.1.2.bin`. Not 80 (dossier to correct, comx35 informed). The card waits at PC `C26E`; it has to be in `key_input` to pass the screen automatically.
- Cannot be tested with this pipeline: R8, BAUD/EF4, TOUT tone, anything only on the screen.

**Dartmouth (DTSS-Win, INFERRED).**
- Logs T291..T567 and probe 12 read: `tests/dartmouth/CHECKLIST.md` has 572 rows (PASS 54, FAIL 2, NOT TESTABLE 15, OBSERVED 496, NOT RUN 5); the rows T507..T567 were missing and are added. DTSS-Win hangs on T451, T453, T455, T457 (ILLEGAL FORMULA); T372..T381 were all answered `123`.
- Emulator v3 against DTSS-Win (T291..T506): 187 identical, 24 different (INPUT without answers, the four hangs, the programs without END).
- Redesigned: T361 -> T568, T461..T464 -> T569..T572 (not run on DTSS-Win yet).

## Files

md5: `tools/testsuite/suite.py` 50bd9d89dd3c90cadf6fde43de428609; `tools/testsuite/backends/comx35.py` b431b5beaf4d20f4d6099171fb3ab979; `tests/comx35/tests.json` f5a70f716db41bacc4ea14a298b0a7ad; `tests/comx35/names.json` 2f0599c27519a0d737bc31455aeb92a2; `tests/comx35/paste/box/RUN_ALL.ps1` eb482daf9779f32dfbb3ecd2a5a4df21; `tests/PROCEDURE.md` e169171ec74ff21b385fd77c0807d4b5; `tests/dartmouth/CHECKLIST.md` 7dc99bfe54d867ab26cc39eb45171ebc; `tests/dartmouth/tests.json` 359ff8ed47dcf139941d453aca078412; `tests/dartmouth/names.json` 8e319a93febb3b8a16042b96fab79b8a; `tools/testsuite/gen_dartmouth_cases.py` bffe3c39b414a9dd006e46bc6e812205. Probes: `tests/comx35/probes/p1..p7`.

## Decisions to log

- 2026-12-17: COMX-35 test suite runs on Emma 02 from the command line (XML per case, printer file and F5 screenshot); the backend is `tools/testsuite/backends/comx35.py`, paste-style (`--export`, `--compare`).
- 2026-12-18: the printer-not-ready error of the parallel card is 248 (TESTED on Emma 02, both ROMs); the dossier value 80 is wrong.
- 2026-12-18: names C006 and C007 of the COMX-35 cases were freed by the user and reused for probe 7.
- 2026-12-18: Dartmouth cases T361 and T461..T464 are replaced by T568..T572; the old files stay on disk, not exported.

## Not verified

Everything INFERRED until the user sets `verified`. The COMX-35 results come from Emma 02, not from a real machine. T568..T572 are not run.

## Contradictions

`docs/systems/comx35` (printer not ready = 80) against the probe (248).
