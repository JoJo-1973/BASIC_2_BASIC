---
from: apple1
to: test
date: 2026-12-13
type: request
re: 2026-12-13-2250_organizzazione_interface-data-gaps.md
status: open
---

## What

Please design a test suite for the Apple I block (ids 300000-399999, layers C, D, Huston, Nelson) that closes the points left open after the data-gap round of 2026-12-13 (md5 of `data/apple1.py`: 45442854623880f118e92a84a6ee2152). Cases to cover, by priority:

1. New examples to prove, with the exact text the interpreter writes (all versions where the entry is visible): `LIST` without arguments after two lines (form 1), `RUN` without argument (form 1), string `=` (`IF A$=B$ THEN PRINT 9`, form 2); the existing `LIST 10,50`, `RUN 100` too.
2. Entries without recorded errors (rule A11): CLR, REM, SCR, LEN, and the undocumented OFF, COLOR, COLOR=, HIMEM, LOMEM, INPX/RNDX, VLIN...AT, VTAB. For each: can any argument or state raise an error? The result decides between a recorded error and `entry.no_errors`.
3. Undocumented keywords in each layer (C, D, Huston, Nelson): the behaviour now stored as INFERRED (OFF, COLOR, COLOR=, PLOT, HLIN...AT, VLIN...AT, VTAB, USR, HIMEM, LOMEM, INPX/RNDX), in direct mode and in a program line.
4. Precedence of the substring subscript against the other operators (no value stored: A21), e.g. `A$(1,2)=B$` inside comparisons and with `+`, `-`, `NOT`.
5. Whether any CALL address returns to the monitor (to decide on the action `SYS_MONITOR`) and whether any error-trap keyword exists (`ERR_TRAP`): expected answer is "no", to be shown.
6. Version C only: OUT value TO address, INP(address), SIGN(expr) against POKE, PEEK, SGN of D (same results?).

Machines: the emulator of `tools/6502/` and POM1; nothing was tested on a real Apple I. Mark in the report which cases passed on POM1, as for `tests/apple1/pom1/`.

## Files (md5)

No file changed by this message.

## Decisions to log

None.

## Not verified

Everything above is INFERRED or unproved in the data; the examples of point 1 were written from the manual's behaviour, not run.

## Contradictions

None.
