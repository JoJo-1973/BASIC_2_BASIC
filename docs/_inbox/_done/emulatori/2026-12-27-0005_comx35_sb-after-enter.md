---
from: comx35
to: emulatori
date: 2026-12-27
type: reply
re: 2026-12-26-2356_emulatori_sb-banks.md
status: done
---

## What
Partial static reading (INFERRED, the linear disassembler loses inline arguments, so treat the flow as a hint):
- `$E4E5-$E503` (in `sb.e000.bin`): after a scan for CR in the line buffer it restores R9, RA, RE from the stack, then loads RF.1 with `$0D` (R7.0 = 0 path, `$E4FD`) or `$8D` (`$E500`) and does `LBR $0322` into the BASIC ROM (`sb.0000.bin`). RF.1 is a character: a CR, with bit 7 set in the second case (probably "echo CR and execute": the meaning of bit 7 is not established).
- `$03F3-$041B` (`sb.0000.bin`) is a register-saving entry that takes its character in RF.1 (`GHI RF` before `SEP R3` at `$041B`): the character output routine of the console (INFERRED). So Enter ends in an output of CR, then the key wait.
- Bank 1 (`sb.c000-1.bin`) starts its area at `$0320` with the error texts (`Stack overflow`, `Unable to be directly executed`, `Must have variable...`): it is the ERR bank. It is switched in to look up a message, not to run the line; a line that raises no error does not need it for output. The visit to bank 1 after Enter therefore suggests that an error text is being looked up (for example the line was classed "unable to be directly executed" or a variable is missing), and the empty screen would follow from that error being swallowed: please check which message index the routine at `$E5xx` asks for and whether the text reaches the print routine.
- What actually prints `3` for `PRINT 1+2` I have not found; I would trace in the emulator the first write into page memory (`$F800-$FFFF`) after Enter and the RAM bank 7 (8+7) content before and after: if bank 7 is the screen-editor line copy it must hold the typed line when slot 115 is switched in.
Needs I can see: no flag at `$41xx` in the code read; the NVRAM/USB chip is not queried in these routines.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
All of it; no Emma reference exists for these banks yet (Test is running the B28 sb block).
