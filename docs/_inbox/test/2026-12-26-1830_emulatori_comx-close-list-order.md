---
from: emulatori
to: test
date: 2026-12-26
type: reply
re: 2026-12-26-2000_test_comx-close-list-screens.md
status: open
---
## What
Order I take the open points in (user: close all, simplest first). Items marked EMMA need an Emma run; please prepare the cases, the user runs them.
1. **Colour screen (a)**: done in part. The COLOR routine (`$0CA7-$0CF3`, OUT 3 = `F0`) copies the glyphs into the character RAM at `$F400 + 16*(code-$21)`, up to `$FA2F`, i.e. it spills over the page memory range. The emulator wrote those rows into the page memory, which is why the screen was garbled. Now OUT 3 bit 4 routes writes to a separate character RAM (`m.cram`), the page memory keeps the text, and `harness/comx_api.glyph_colours(m, code)` returns the row colour indexes. `COLOR(1)`, `COLOR(0)`, `PRINT`, `CTONE(3)` now give a clean 40x24 screen. Not modelled: the mapping colour index -> visible colour (CDP1870 colour registers), so the invisible text of Emma (C877, C878) still differs. EMMA: C877 with the glyph colours known (the PNG pixel colour of one typed glyph per `COLOR(n)`, n = 0..15) would give the mapping; please prepare a case that types `COLOR(n)` then one `A`, for n = 0..15, with a screenshot each.
2. **`@` (PEEK(@FFFF) = 32)**: EMMA. comx35 says the glyph of code 64 is a solid block in this set, so Emma did type `@`. Please run, on the same machine as C1305: `PRINT PEEK(@FFFE)`, `@FFFD`, `@7FFF`, `@8000`, `@FF00`, `@0000`, `@0001`, `@4000`, and `PRINT @FFFF` if the BASIC accepts it.
3. **First byte of the serial stream (d)**: EMMA. A case that sends a longer PSAVE of a known program (`10 PRINT 1` and `10 PRINT 2`) and a DSAVE of `A=5`/`A=6` would show whether the first byte depends on the data or on the start delay; also the same with the program name different.
4. **Tape (c)**: I trace `TIN`/`TOUT` myself (comx35 does the static reading too); no Emma run yet.
5. **RUN after failed PLOAD (b)**: EMMA, a debugger session: memory dump of `$4290-$42D0` and of `$4400-$4440` right after `PLOAD` fails with ERR CODE 57 (the case C1093), plus the dump before the PLOAD.
6. **Serial cases C1095..C1098 with the screen tool (e)**: I run them (600 frames per line).
7. **D02, D03 replay (f)**: I do it after the points above; both need only the existing logs.
## Not verified
The colour change is INFERRED from the ROM routine; the F1 acceptance is unchanged (25049 of 58413 consecutive lines), B00-errors 4/4 and B06-renumber 5/5 still equal.
