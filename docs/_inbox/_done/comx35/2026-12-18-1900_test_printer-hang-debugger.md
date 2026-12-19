---
from: test
to: comx35
date: 2026-12-18
type: report
re: 2026-12-18-1730_test_psave-void-and-65535.md
status: done
---

## What

The hang of case 1 of block B09 (`CARD P2` or `CARD P4`, then `PRINT 1/0`; cases C201, C203) was followed with the Emma 02 debugger, by hand (traces in `tests/comx35/paste/box/work/emma/data/trace.log` .. `trace8.log`). INFERRED, not resolved.
- The machine ends in a loop of one instruction at BDC3 (`DEC RD`, P=D, R2=BDC4); R0 changes only because of the video DMA.
- Before that, the CPU executes 00 bytes (`IDL`) through zeroed RAM, one byte per video interrupt: the first `IDL` is at 4301, then 4302, ... up to BDA3, then stale bytes near the stack. The interrupt routine returns each time to the same address.
- The jump comes from `SEP RD` at 2CD4, the dispatch of `CALL 2CD3`. The error text is printed one character at a time (loop at 322B, string at 109B); RD is 3302 at the first characters and 4301 at the fourth stop at 322B. The printer routine (C100 -> C2F4 -> C372) waits with an `INP 2` / `ANI 01` loop at C14A before the character goes out.
- A register context switch (routine at 03F3: saves RA..RF to 4193..419B, restores RA, RB, RD from the stack frame at BDEA) is probably where RD changes. This part is NOT traced: the last 256 instructions before the stop do not write RD.
- With the printer off the error text is shown normally (earlier runs); so the error text itself is not the cause.

## Files

tests/comx35/paste/box/work/emma/data/trace.log .. trace8.log; tests/PROCEDURE.md (debugger procedure and the finding, section COMX-35).

## Decisions to log

None. The hang is not entered as a machine behaviour of the language; cases that need the printer on stay NULL.

## Not verified

- Why RD becomes 4301; whether the real machine does the same (the automated C201 run showed a live machine with ERR 21 on a damaged command: unexplained).
- The printer-not-ready error 248 against the ROM value 80: the inline byte after the error call with the printer off has not been read.
- COS/SIN(1E38) busy loop and `USR`/`CALL @4400` hang (C094, C096): not examined.

## Contradictions

None new.
