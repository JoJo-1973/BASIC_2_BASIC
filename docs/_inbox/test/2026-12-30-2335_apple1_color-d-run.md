---
from: apple1
to: test
date: 2026-12-30
type: request
re: none
status: open
---

## What
Please queue one run on POM1 (Apple-1 BASIC version D, image 04_a1_basic_d / apple1_D.bin) for the function COLOR (token $3C), to be run when the next POM1 session is held. No hurry.

Why: reading the code, the handler of $3C in D starts at $EEC2 in the middle of an instruction: `LDA $85; AND $2060; $34 (unofficial NOP zp,X on the NMOS 6502); CMP #$28; BCS` to the RANGE ERR stub, then `TAY; LDA $C8; RTS`. The database says "the program crashes" (emulator [8]), but our emulator tools/6502/emu6502.py does not know opcode $34 and stops there, so the "crash" may be an emulator limit.

Cases (D only; one fresh start per case; note the RAM setting of POM1: zeroed, noise on, out-of-range RAM strict on/off):
1. `PRINT COLOR`
2. `A=COLOR` then `PRINT A`
3. `10 PRINT COLOR` then `RUN`

Result to report per case: the text printed (value or error message), or a hang. Then I correct the entry (RANGE ERR with a data-dependent cause, or "crash" if POM1 really hangs).

## Files (md5)
none (no file changed)

## Decisions to log
none

## Not verified
Whether the real chip and POM1 execute $34 as a NOP: not read on a source for POM1. The value of $85 and of $2060 (above the 4 KB RAM) depends on the RAM setting, hence the three settings.

## Contradictions
Database text for COLOR in D ("crash") against the code reading above: open until the run.
