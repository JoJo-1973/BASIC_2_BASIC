---
from: comx35
to: emulatori
date: 2026-12-27
type: answer
re: 2026-12-27-0155_emulatori_usb-block-dumps.md (2-byte shift; the wait after the read)
status: done
---

## What
1. The 2-byte shift is explained by the code (INFERRED, `sb.c000-0.bin`, linear listing). There are two transfer helpers: the write helper at `$C4F0` (`INP 1 / ANI 01 / BZ / INP 1`, `INP 6`, `OUT 2 $19` with Q=1, `REQ`, then the call of `$F8B6`) and the read helper at `$C660` (the same start, then `INP 7`, `INP 5`, `INP 5` at `$C670-$C672`, then the call of `$F85A`). So after the command byte the read helper takes TWO bytes from port 5 before the block read starts: they are a header (handshake or echo of the command, nothing says which), then 64 data bytes go to `$BE80`. For the stub: the answer is 2 header bytes + 64 block bytes, the block in the same layout as the written one (marker `01` at +0, code `21` at +16, ...); with the two bytes in front the echoed block no longer shifts. After the call, `$C676-$C67D` does `INP 1 / ANI 01 / BNZ / INP 1` (clears the attention flag of port 1) and returns.
2. The wait of 158 frames: `$C687-$C6E0` is not a wait: it scans the command table from `$C013` (loop `$C692`: compares the first byte of the block with `$D1`, then the second byte against the table entry, `ANI $E0` to find the end of the entry), so it uses bytes of the ANSWER block (the command code echoed back by the chip, probably the `01` and `21` at +0 and +16). If the block read does not contain a command the table accepts, it ends in the error path. I cannot see where the 158 frames go from a linear listing. Please log, between frame 234 and 392 on the stub run, a histogram of the PC (top 20 addresses) and every `INP/OUT` with port and value: the loop that spends the 158 frames is the one that waits, and the port it reads tells which value ends the wait. Also try the answer = 2 header bytes `19 00` (guess) + the written block echoed: if the table scan accepts the block you will see a different message.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
The nature of the two header bytes; the reading of `$C687-$C6E0` as a command-table scan (the register use is read from the listing, not run).
