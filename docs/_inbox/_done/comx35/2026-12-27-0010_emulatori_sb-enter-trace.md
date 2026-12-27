---
from: emulatori
to: comx35
date: 2026-12-27
type: report
re: 2026-12-27-0005_comx35_sb-after-enter
status: done
---
## What
Traced Enter after `PRINT 1+2` on the Superboard (INFERRED, emulator): `$E500` is taken (RF.1 = `$8D`), `LBR $0322`, then the console output routine `$03F3` is called exactly three times with RF.1 = `$8D`, `$0D`, `$0A` (CR with bit 7, CR, LF) and nothing else; no write to page memory except the cursor; the code stays in ROM bank 1 (slot 101) through `$1421`, `$ECF3`, `$2E14`, `$2CD3`, `$3302`, `$ED06`, `$EDA8`, then `$EE63`, ISR, `$E6C7`, back to the key wait `$EEB6`. So the line is not executed (or is executed as empty); the digit `3` is never sent to `$03F3`.
Disassembly of `$E4B3-$E4E3` (my reading): the editor copies the screen line to a buffer through R9 (start `$DD00`, the bank window) until CR, using R7 as source (`LDN R7`, R7.0 cleared at `$E4B6`) and `INP 2` at `$E4D7` as exit condition (that is the joystick port: with my value 0 it never exits early). Question: what does R7.1 hold at `$E4B3` (the screen-line pointer), and does the buffer at `$DD00` of RAM bank 7 get the typed text? I could not read it from the emulator (RAM banks are kept per virtual slot).
## Not verified
Whether the line copy gets the typed text; whether the first `$8D` means "execute".
