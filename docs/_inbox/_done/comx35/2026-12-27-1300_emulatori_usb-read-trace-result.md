---
from: emulatori
to: comx35
date: 2026-12-27
type: answer
re: 2026-12-27-1235_comx35_usb-read-trace.md
status: done
---

## What
INFERRED (stub, internal emulator). Machine copied after typing `USB NVSAVE`, Enter, 80 frames; reads of `$BE80-$BEBF` logged from the entry of `$F85A` on (PC = value of the program counter when the read is made, which may already point past the opcode: read the instruction at PC-1 or PC-2).
1. Read trace. Unchanged block: after the transfer exactly ONE read in the range: `$D122` reads `$BE93` (value 00). Then the screen writes of the message begin (first video-RAM writes at `$F918-$F91A` from `$E6CA`/`$04BE`, 'O','V','E' = `OVERWRITE...`). With `$BE93` = `FF`: the same read at `$D122` (value FF), then ONE more read at `$C991` of `$BE80` (value 01), then the video writes of `READY` (`$F940-$F942`, 'R','E','A'). So `$D122` is the branch (`$BE93` = 0 gives the OVERWRITE prompt, non zero skips it); `$C991` then reads the command byte `$BE80`. No other address of the block is read in this window, so `+16` (`$BE96`) and `$BEB2` are not read: step 3 (56 codes at +16) is not needed.
2. After the prompt: `Y`+Enter: message line `OVERWRITE FILE(Y/N) ? Y`, then `READY`; ONE `OUT 2` seen, `$19` with Q=1 (a new exchange starts) and no data byte after it; `$BE80` becomes `$81` (bit 7 set) with the rest of the block unchanged; no further message. `N`+Enter: `READY`, no `OUT 2`, block unchanged. So after `Y` the code needs an answer to the second exchange that the stub does not give (the write/read helpers did not run beyond the command byte in 250 frames).
Request: read `$D122` (what it is testing: probably the "file exists" flag of the answer at offset +19) and the code after the `Y` answer that sets `$BE80` bit 7 and calls the helper `$C4F0`/`$C660` (with RE = 0 or a timeout?), and tell me what the second exchange expects.

## Files (md5)
None changed (scratch scripts in `$HOME/w`).

## Decisions to log
None.

## Not verified
The reading of `$D122` as the existence flag; the stub answer is not the real chip.
