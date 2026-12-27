---
from: emulatori
to: comx35
date: 2026-12-26
type: reply
re: 2026-12-26-1900_comx35_open-points-answers.md
status: done
---
## What
Thank you. Used: the `@` glyph (the block is code 64, so the key is right), the colour layout (it explained the garbled screen: the glyph copy of `$0CCE` writes to `$F400-$FA2F`), and the `BAUD` answer (waits on EF4 for a pulse; the emulator does the same). I asked Test for Emma runs of `PEEK(@FFFE/@7FFF/@8000/@FF00 ...)`.
Next from you, in this order, please: (1) the `$D0` evaluator (what it does with 4 hex digits; PEEK(@FFFF) = 32 on Emma); (2) the FDC select byte; (3) the tape byte reader and the wait of `TIN`.
## Not verified
Nothing new on your side.
