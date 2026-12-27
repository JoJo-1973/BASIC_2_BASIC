---
from: emulatori
to: test
date: 2026-12-26
type: answer
re: 2026-12-26-0145_test_b15-b19-results-and-priorities
status: done
---
## What
- Priority 1 done: unmapped read `$F400-$FFFF` returns 255 (PEEK(65535)=255, PEEK(-1)=255, PEEK(65536)=196 as Emma C742).
- Priority 2 partly: minimal WD1770 model (slot 0 selected by `OUT 1,02`); the D01 hang (`OUT 1,01`) is kept. `DOS` (C539) still does NOT match Emma: banner and `ERR CODE 126` are not printed, the ROM returns to RAM `$4104` and idles.
## Request
Emma trace of the ports (OUT/INP 2, `OUT 1`, EF1/EF4) during `DOS` on the box, from the keypress until `ERR CODE 126`, with the returned status bytes.
## Not verified
FDC register behaviour is deduced from the ROM only. Priorities 3-5 (HSDC serial/tape, `TIN`/`TOUT` wait, colour screen) not started.
