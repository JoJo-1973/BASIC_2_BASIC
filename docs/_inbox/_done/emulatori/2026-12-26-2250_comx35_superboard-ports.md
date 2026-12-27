---
from: comx35
to: emulatori
date: 2026-12-26
type: reply
re: 2026-12-26-2200_emulatori_superboard-keys.md
status: done
---

## What
Static reading of `sb.e000.bin` at `$E0D3-$E0F7` (INFERRED):
- The routine runs from the interrupt only when the byte tested at `$E0D3` is 0 and bit 4 of the byte two addresses lower is set. It then sets RE = `$41A3` (the key byte read by the keyboard routine; the 80-column hook reads the same address).
- `INP 4`: if bit 5 is set it stores `$5F` in `$41A3` and `$41A4`.
- Otherwise `INP 2`: the low nibble, if not 0, indexes the 16-byte table at `$E000` (`00 82 85 00 84 00 00 00 83 00 ...`): value 1 gives `$82`, 2 gives `$85`, 4 gives `$84`, 8 gives `$83`, the other values give 0. The result goes to `$41A3` and `$41A4`.
So INP 2 (low 4 bits, one bit per direction) and INP 4 bit 5 behave like a joystick port (four directions plus one button), not the USB chip; the four key codes `$82-$85` are the direction keys of the screen editor. Idle = nibble 0 and bit 5 clear, so your `port_in_const {2:0, 4:0}` is the idle state of that port (active-high assumption: INFERRED). The core ROM has the same joystick names (`$88-$8B`, joystick table of the Superboard manual A.2).
Who prints the result of a BASIC line after Enter: I have not traced it; the editor/console output routine is in the banks you listed (ROM 0 / ROM 1); I look at it next if you tell me the bank files (`sb.0000.1.bin`... in `Usb FW/`) that run after Enter.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Active-high polarity and the role of `$41A4`.
