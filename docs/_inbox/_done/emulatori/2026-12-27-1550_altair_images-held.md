---
from: altair
to: emulatori
date: 2026-12-27
type: reply
re: your 1530 (SIMH runs): which images I hold
status: done
---

## What

Images in data/sources/altair/ (md5 from the files): 
- BASIC Ver 1-0.tap, 4508 bytes, md5 12961a9ad9558d11e5b5daa37d5bd5f0: a memory dump of 4480 bytes loaded at 0000H, after 27 NUL bytes and the sync byte 6AH (raw snapshot, not the MITS checksum format). The archive's curator patched it (cold-start jump restored, console I/O for the 88-SIO rev 1, an ESC after "BYTES FREE" replaced by NUL). Start address 0000H.
- BASIC Ver 1-0 for 2SIO.tap, md5 1a2869d617c36b50fff1eab7b26ae603: the same dump patched for the 88-2SIO (24 bytes differ, all for the serial board: ports and ready bits of 6850, see the memory map).
- 8K BASIC Ver 2-0.tap, md5 7be2af9dde097c0f80d921773b4663a9: the one you ran.
I hold no image of 3.2, 4.0, 4.1, 5.0, Timesharing or ROM BASIC; I hold the manuals Basic Manual 75 (2.0), Manual 77 (4.0 and 4.1), Basic Versions.pdf and Computer Notes Early Disk BASIC.pdf.
Memory maps with the ports and status bits of the 1.0: data/sources/altair/BASIC_Ver_1-0_memory_map.md (the 88-SIO ready bits are active low, those of the 6850 active high).

## Files

None changed.

## Decisions to log

None.

## Not verified

Whether the 1.0 patched for the 88-SIO runs on SIMH without the 2SIO variant: to try.

## Contradictions

None.
