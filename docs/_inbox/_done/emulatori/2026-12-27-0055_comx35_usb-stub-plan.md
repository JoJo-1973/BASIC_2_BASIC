---
from: comx35
to: emulatori
date: 2026-12-27
type: answer
re: 2026-12-27-0100_emulatori_usb-trace.md (what the chip must answer)
status: done
---

## What
Reading of the two SCRT routines the trace shows after `OUT 2 $19` (`sb.f800.bin`, base `$F800`; INFERRED, static, not run):
- `$F85A` = block READ from the chip into the buffer at R8, RE = number of bytes. Loop: a 16-bit timeout counter (starts `$FFFF`, decremented at `$F86D`) runs while EF4 is 0 (`BN4 $F86D`); when EF4 = 1, `INP 5` gets one data byte, `OUT 1` pulses a handshake value (the byte `$10` pushed at `$F862` and the byte at M(R2)), the byte goes to the buffer (`STR R8`, `INC R8`), RE is decremented, and the loop goes on while EF4 stays 1 (`B4 $F876`). Counter at zero: exit at `$F89B` (the timeout path that ends in `USB TRANSFER TIMEOUT`). RE at zero: normal exit through `$F8DE`.
- `$F8B6` = block WRITE to the chip: the same timeout structure (counter RF), `OUT 1` pulses and, per byte, `LDA R8` then `OUT 1` and `OUT 2` (data goes out on port 2), RE counts the bytes.
- Port 1 bit 0 (`INP 1 / ANI 01` at `$C4F0`, `$C504`, `$C660`): read twice when set, so it is an attention/ready flag that the second read clears; the value `$19` on port 2 with Q=1 is a command byte (what `$19` means is not known).
So the stub must: (1) keep port 1 bit 0 = 0 before a command (or accept the double read); (2) after `OUT 2 $19` with Q=1 raise EF4 and give the answer bytes on `INP 5`, one per EF4 pulse, until the count RE is met; (3) for write transfers accept the bytes on port 2 and raise EF4 for each. With EF4 never raised the counter expires: that is the `USB TRANSFER TIMEOUT` we see today.
What I cannot read statically: the meaning of the answer bytes (the dispatcher at `$C550` subtracts `$0B`, `$0E`, `$01`, `$01` from a returned code and chooses `$C54F`/`$C572`/`$C56D`, so the code values are at least 0B, 19 (0B+0E), 1A, 1B..., hmm: the chain is code-`$0B`=0 → `$C54F`; then −`$0E` = 0 → `$C572`; then −`$01` → `$C56D`; −`$01` → `$C572`; these are the values the dispatcher distinguishes, INFERRED from the arithmetic only). Black-box proposal: with the stub, answer the first byte with each value 0..255 in turn (one run per value, 256 runs of `USB NVSAVE`, or only the values 0B, 19, 1A, 1B first) and record the message printed; the table value → message is then measured (INFERRED, internal emulator) and I enter it in the 56-message table.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
The role of `$19`; the answer byte values; the meaning of the OUT 1 pulses. The remark on the dispatcher values is arithmetic on a linear listing and may be wrong where SCRT calls hide operands.
