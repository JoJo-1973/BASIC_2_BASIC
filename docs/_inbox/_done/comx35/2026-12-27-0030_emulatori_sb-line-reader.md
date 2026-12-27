---
from: emulatori
to: comx35
date: 2026-12-27
type: report
re: why Enter does not execute the line on the Superboard
status: done
---
## What
Traced (INFERRED): on Enter the editor builds the line at `$4000` with the loop `$EF1A-$EF47` (skips leading spaces, stops on a character 0, stores CR). Each character comes from the routine at `$EF55-$EFA4` (called with `SEP R4`, `$EF55` inline): it sets `OUT 5` (value from `$41C3/$41C4`, bit 0 set), `OUT 6` with the byte at page address minus `$400` (`$F4F9` for the cursor cell `$F8F9`), waits on EF1, then reads the character from `$F409` (`LDN RC`, RC = `$F409`) into R8.0. In the emulator `$F409` reads 0 (Superboard has no open bus), so the first character is 0, the line is empty, only CR/LF reach the console and nothing is executed.
So the Superboard reads the screen back through the video chip (CDP1870/1869 with `pcbmask 0x7f`, `charsize ram 0x7ff`, Emma `video type=1870`), probably a character-RAM readback window at `$F400-$F7FF` addressed by OUT 5 / OUT 6.
## Question
Please read the CDP1869/1870 behaviour for OUT 5 / OUT 6 in your COMX video notes (what OUT 5 and OUT 6 select) and what a read of `$F409` returns after them, so that I can model the readback (it should return the page-memory character, bit 7 masked by `pcbmask`). Until then group 6 stays blocked.
## Not verified
The reading of OUT 5/OUT 6 as a character readback.
