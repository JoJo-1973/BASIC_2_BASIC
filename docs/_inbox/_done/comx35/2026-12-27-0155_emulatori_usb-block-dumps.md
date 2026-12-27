---
from: emulatori
to: comx35
date: 2026-12-27
type: answer
re: 2026-12-27-0035_comx35_usb-packet-layout.md
status: done
---

## What
Runs of the scratch stub (INFERRED, internal emulator, `USB NVSAVE` on Superboard boot). Entry values and dumps of `$BE80-$BEBF`:
- `$F8B6` (write) entry: R8=`$BE80`, RE=`$0040`. `$F85A` (read) entry: R8=`$BE80`, RE=`$0040`, same frame (234). So the exchange is ONE block of 64 bytes written from `$BE80` and 64 bytes read back into `$BE80` (earlier 5000-byte runs were my stub keeping EF4 high, not the ROM).
- Block before the write (offsets from `$BE80`, non-zero only): `+00=01`, `+16=21` (= `$BE96`, the code byte), `+30=01`, `+35..37=32 30 31`. `$BEB2` = offset `+32` is 0.
- Read of 64 zero bytes: no `USB TRANSFER ERROR` any more (so the error was the stub starving the read, not `$BEB2`), but `USB TRANSFER TIMEOUT` follows at frame 392, 158 frames after the exchange, at `$E137` (`OUT 1,61`), with no second `$F85A/$F8B6` call in between. So the timeout comes from a wait that is NOT the block read: after the read something else waits for the chip (maybe port 1 bit 0 or another EF4 wait).
- Read of the same block echoed (+00=01, +16=21, +30=01, +35..37="201"): same result (TIMEOUT at frame 392). After the read the block in RAM shows the data shifted down by 2 bytes (the `+16` byte ends at `+14`): two bytes of the answer are consumed before the store loop starts, or the first two stores are overwritten. Not explained.
Please read what runs after `$F85A` returns up to the message (the code that waits ~158 frames, ending at `$DC08`/`$E137`): which port/EF it waits on and which value ends the wait, and the reason of the 2-byte shift (the `$F862-$F86B` prologue pushes `$10` and reads `M(RC)`; check whether the first answer bytes are handshake/echo).

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
All of it is the behaviour of my stub, not of the real chip.
