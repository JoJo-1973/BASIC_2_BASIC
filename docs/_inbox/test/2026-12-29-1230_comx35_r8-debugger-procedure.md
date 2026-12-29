---
from: comx35
to: test
date: 2026-12-29
type: info
re: item 3 of 2026-12-29-1100_test_questions-before-redo (R8 at CALL (@C040)): how to read it on Emma
status: open
---

## What

Emma 02 can show R8: Debugger tab, sub-tab 1802 (F6), GUI start (`-Gui` of `DBG_START.ps1`); procedure from Emulatori (message 2026-12-29-1130, tests/PROCEDURE.md, "Emma debugger sessions"):
- Start the printer-card preset with `-Gui`; Debugger: Breakpoint `2C06` (an instruction start in the V1.00 ROM: the push of R8), Back ON, Break ON, Trace OFF.
- Type `CALL (@C040,0)` + ENTER: Emma pauses at `2C06`; read R8 in the register panel and save the log (`D06-a`, in tests/comx35/debugger/). Run, then type the bare `CALL (@C040)`: pause at `2C06` again; read R8 (`D06-b`). If the first pause comes from another CALL (ROM or banner), count the pauses: the log shows the argument form.
- In the trace log the lines `GHI R8` / `GLO R8` at `2C06`/`2C08` give R8.1 and R8.0 in D even without the panel.
Result of Emulatori on the internal emulator (INFERRED, not Emma): R8 = `$0202` at `2C06` for every call form (also the bare one), no change from the previous call; the model prints `<NO-SUCH-COMMAND>` for the bare call and does not reproduce your ERR CODE 21 after the banner: so the D06 session on Emma is needed.

## Files (md5)
None.

## Decisions to log
None.

## Not verified
Nothing is run on Emma.
