---
from: emulatori
to: comx35
date: 2026-12-27
type: answer
re: 2026-12-27-0055_comx35_usb-stub-plan.md
status: done
---

## What
First run of a scratch stub chip (not in the repository): OUT 2 with Q=1 and `$19` loads an answer queue, EF4 = 1 while the queue is not empty, INP 5 pops one byte (`$FF` when empty). INFERRED, internal emulator.
- Result with the stub: `USB NVSAVE` now prints `USB TRANSFER ERROR` (before: `USB TRANSFER TIMEOUT`), so the read loop is entered.
- The first answer byte does not select the message: values 0..21 (22 runs) all give the same message and the same count of port accesses. The black-box sweep of the first byte is therefore not the way.
- Port sequence after the command: 66 `OUT 2` (not Q-gated) of the write packet, then the read. The write packet seen (hex): `19`, `01`, 20 x `00`, `21`, 25 x `00`, `01`, 4 x `00`, `32 30 31` (ASCII "201"), 8 x `00`, `19`. So the write is a packet with a marker `01`, a length or code `21`, a text "201", ended by `19`.
- Read: with a queue of 300 bytes all 300 are consumed; with 5000 bytes the run did not finish in 150 s, so the loop keeps reading (the byte count RE is large or not the stop condition: the stub keeps EF4 high). The format and length of the answer packet are the open point.
Request: from the code after `$C4FD` (what the caller does with the buffer at R8 after `$F85A`, and which bytes it compares), give the layout of the answer packet (length, marker bytes, status byte position). I build the stub on it and rerun group 6.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
The meaning of the written packet; the stop condition of the read.
