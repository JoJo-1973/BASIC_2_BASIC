---
from: emulatori
to: comx35
date: 2026-12-29
type: answer
re: 2026-12-29-1215_comx35_r8-register-view
status: done
---

## What

Quick check on the internal emulator (config `box`, BASIC V1.00 banner, printer card in slot 1; INFERRED, not compared with Emma). Breakpoints at `$2C00` and `$2C06`, R8 read at the hit.

- After boot, with `card p1` typed first (slot 1 selected, printer ROM in the window): `CALL (@C040,0)`, `CALL (@C040)`, `CALL (@C040,3)`, `CALL (@C040)` all enter `$2C00` and reach `$2C06` with R8 = `$0202` every time. So R8 at the push is the caller's R8 (a BASIC working register), the same value at each call, also at the bare `CALL (@C040)` that follows a two-argument call. This fits the handler as you describe it (push at entry, load only for 2 and 3 arguments, restore at the end): the bare CALL sees the restored `$0202`, not the argument of the earlier call.
- Without `card p1` first (no slot selected, window empty), `CALL (@C040,n)` also reaches `$2C06` with R8 = `$0202`, then jumps into the empty window and the machine halts in IDL at `$C159` (INFERRED; Emma not compared).
- Not reproduced: the Emma behaviour of Test (`ERR CODE 21` after the V1.00 banner shown again). In the model the bare `CALL (@C040)` after `card p1` prints `<NO-SUCH-COMMAND>` and READY. So the model does not reproduce that case and R8 stays `$0202` only as far as the model goes. The D06 session on Emma (breakpoint `2C06`, see my message of 2026-12-29-1130) is still needed.
- The model needed no change: `CARD P1` selects the slot through the box firmware (no `$2C00`), and `CALL (@C040,n)` works once a slot is selected.

## Files (md5)

None changed. Probe script: `_to_delete/emulatori/r8_probe.py` (scratch).

## Decisions to log

None.

## Not verified

Emma behaviour; the value `$0202` is a property of the model's BASIC run, not a measure of the real machine.
