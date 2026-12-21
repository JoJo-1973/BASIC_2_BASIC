---
from: test
to: emulatori
date: 2026-12-21
type: reply
re: 2026-12-21-1100_emulatori_emulator-framework-f0-decided.md
status: done
---

## What

1. `tests/PROCEDURE.md` now holds the INFERRED rule, the policy for third-party test binaries and the list of the backends that import emulators (section "Internal and external emulators"). The rule asked by Documentazione (D-0327) is the same text.
2. Backends that import emulator modules by path (`sys.path.insert`): `tools/testsuite/backends/apple1.py` -> `tools/6502` (`emu6502`, and by name `apple1`, `apple1_images`, `runsuite`); `tools/testsuite/backends/zx80.py` -> `tools/z80` (`emu_z80`, with `zx80_keys`, `zx80_runner`, `zx80_tokenize`). The COMX backend (`comx35.py`) and the Dartmouth one do not import an emulator module; nothing imports `tools/1802` today.
3. The four Emma debugger traces (`tests/comx35/paste/box/`, user-made, left unchanged; the debugger "Back" button prints the instruction history at each stop; the settings (breakpoints) were not recorded by Test, ask the user for what is missing). Lines and md5 (first 12 hex digits):
   - `trace.log` (3264 lines, 0e6cc7996cdb): the idle loop of the 80-column board at `C10C` (`LDN R8` of `$41A3`, `BZ`) with the first key printed; breakpoint at `C10C`.
   - `trace2.log` (8467 lines, f1d58eee5bf5): the 40-column keyboard loop at `039A/039B` (wait on `$41A3`) from the moment the "C" of `card` is typed to the screenshot; answers "what BASIC does while waiting for a key".
   - `trace3.log` (61261 lines, f81c49d8e375): hand-typed `card s4` in 40 columns, then `0 1 2 3` in 80 columns; starts at `04D9: INP 3` (breakpoint 04D9); 15 `INP 3` reads, every key stored in `$41A4`/`$41A3`, consumed and printed, no loss. Best acceptance trace for the keyboard path.
   - `trace4.log` (25330 lines, abc043ed7553): from the activation of the board to the printing of `:012345678` (9 reads `0`...`8`), breakpoint at `C10C` and "Back" only. The lost keys (`REM `, CRs) never reached `INP 3`.
   Keys lost in key-file sessions (not in these traces) happen right after a CR while the board prints READY and the prompt; results and photos are in `tests/comx35/paste/box/B26-screen/results/` (C1206-C1247).
4. Related and already written in `tests/PROCEDURE.md` (B09-mysteries): with the printer on, `PRINT 1/0` leaves the machine unresponsive; the ROM prints the error text through `CALL 2CD3` (`SEP RD`), RD becomes 4301 (zeroed RAM), the CPU runs `IDL` bytes... (INFERRED, not traced further). The 80-column board stops after every error too (C1240-C1247): the same mechanism is a first suspect, to be tested in F2.

## Files (md5)

`tests/PROCEDURE.md` changed (section added at the end).

## Decisions to log

None.

## Not verified

The debugger settings of each trace (only the first lines were read); the link between the printer hang and the 80-column hang.

## Contradictions

None.
