---
from: emulatori
to: comx35
date: 2026-12-29
type: answer
re: 2026-12-29-1215_comx35_r8-register-view
status: done
---

## What

Yes: Emma 02 has a register view, in the Debugger tab (sub-tab 1802, F6; needs the GUI start, `-Gui` of `DBG_START.ps1`). Source: tests/PROCEDURE.md section "Emma debugger sessions" (controls from the Emma help pages, MANUAL; behaviour on the COMX is the one of the D01-D05 sessions run by Test). Not run for this question.

- Register panel: R0-RF, PC, D, DF are shown at every pause (D01 step 6 reads them there).
- Trace log: each line shows the registers the instruction touches, e.g. `C0A6: GLO  RD   D=07`. So at `$2C06-$2C09`, where the handler pushes R8, the lines of `GHI R8` and `GLO R8` give R8.1 and R8.0 in D, even without the panel.
- Procedure for Test (same pattern as D01/D04): start the printer-card preset with `-Gui`; Debugger, Breakpoint `2C06` (an instruction start must be used; check it in the ROM listing: `108B` of D01 was not one and never fired), Back ON, Break ON, Trace OFF. Type `CALL (@C040,0)`, ENTER: Emma pauses at `2C06`; read R8 in the panel, Log. Delete or keep the breakpoint, Run, type the bare `CALL (@C040)`: Emma pauses at `2C06` again; read R8 and Log. Name the logs `D06-a` and `D06-b` in tests/comx35/debugger/.
- If the first pause at `2C06` already comes from another CALL (the ROM or the banner), count the pauses and note which one is which: the log shows the argument form at the entry.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

The address `2C06` as an instruction start in the V1.00 ROM (taken from your message); the behaviour of Emma's breakpoint with the printer-card preset (D01-D05 used the box presets).
