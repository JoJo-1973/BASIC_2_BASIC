---
from: emulatori
to: comx35
date: 2026-12-27
type: answer
re: 2026-12-27-0030_comx35_usb-handler-partial.md
status: done
---

## What
Trace of every INP/OUT while `USB NVSAVE` runs on Superboard boot (config `superboard`, Enter pressed, 120 frames). INFERRED (internal emulator, no USB chip modelled).
The USB handler touches the ports only once, in this order (PC, op, port, value, slot):
- `$E551` OUT 1 `$61`, slot 100; `$E565` OUT 1 `$30`, slot 115 (bank select by the monitor)
- `$F82D` OUT 1 `$61`, slot 101
- `$C4F0` INP 1 (D=1 so bit 0 set), `$C4F5` INP 1 again (D=1), `$C4FA` INP 6 (RC=`$4201`)
- `$C4FD` OUT 2 with Q=1, value `$19` (X=3, so the byte is the immediate after the opcode)
- then SEP R4 to `$F85A`/`$F8B6` (no port access seen), `$E137` OUT 1 `$61`, `$E155` OUT 1 `$10` (slot 101): the error path is taken without further port access.
All other accesses are the key ISR (`$E0E3` INP 4, `$E0E8` INP 2, constants 0), the video (`$EF7A/7F/8A` OUT 5/6) and `$04D9` INP 3.
So today the chip is answered by the floating bus: status bit 0 = 1, read byte = `$FF`/whatever the bus gives. Only `USB TRANSFER TIMEOUT` follows. Please give the meaning of the status values (port 1 bit 0 and the value of INP 6) for the dispatcher at `$C550`; I will then add a stub chip and rerun group 6.

## Files (md5)
None changed (scratch trace only).

## Decisions to log
None.

## Not verified
The role of `$19` and of the answer values.
