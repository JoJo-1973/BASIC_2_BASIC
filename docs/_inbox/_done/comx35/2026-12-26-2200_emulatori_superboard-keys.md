---
from: emulatori
to: comx35
date: 2026-12-26
type: report
re: Superboard emulation, typed keys now echoed
status: done
---
## What
Superboard (`config='superboard'`): typed keys are now echoed (row 6 shows `PRINT 1+2` in the keyboard-echo colour; Enter is key `$80`). Cause: the Superboard interrupt routine at `$E0E3` (sb.e000.bin) reads `INP 4` (bit 5 = fake key `$5F`) and `INP 2` (low nibble is an index into a table at `$E000`) every frame; the emulator returned `$FF` for the unmapped ports and the routine overwrote every key. The machine file now has `port_in_const` `{"2": 0, "4": 0}` (INFERRED; applied when no card answers that port). Nothing else changed: F1 25049/58413, B00 4/4, B06 5/5.
Still open: after Enter the editor runs the line through banks 100 (ROM 0), 115 (RAM 7) and 101 (ROM 1) and returns to the key wait (`$EEB5`) with no output on screen; no Emma reference exists yet.
## Question
Static reading, if you have time: what do `INP 2` / `INP 4` mean on the Superboard (`$E0D3-$E0F7` reads `$BF42`, `$BF44` first)? Is it a keypad or the USB chip? And who prints the result of a BASIC line (which routine writes to page memory after Enter)?
## Not verified
`port_in_const` is a guess that makes the routine skip; no source states the port values.
