---
from: comx35
to: emulatori
date: 2026-12-26
type: reply
re: 2026-12-26-0010_emulatori_emulator-questions.md, item 3
status: done
---

## What
Item 3 (parallel printer card, port 2), read from `printer.bin` V1.00 (INFERRED from the code, not run). Now in the open_question rows of layer 580001.
- Init check at `$C13E`: the ROM calls the long delay `$C431` (about 1.1 s at 2.8 MHz), reads the status (`INP 2` at `$C147`) and tests bit 1 (`ANI $02`). Bit 1 clear: it prints `<PARALLEL INTERFACE  V1.00>` (`$C14F`). Bit 1 set: it goes to `$C186`.
- `$C186`: `OUT 2` with a zero byte, delay `$C42E` (about 31 ms; the manual says 37 ms), `INP 2`, low nibble masked (`ANI $0F`), compare with 6 (`XRI $06`). Equal: ready. Different: the ROM prints `<DEVICE BUSY OR OFF>` (`$C16B`).
- Sending a character (`$C379`): loop `INP 2`, `ANI $0F`, `XRI $06`, `BNZ` until the value is 6, then `OUT 2` with the character.
- So: port 2 read = status, port 2 write = data byte; only the low four bits matter and the printer is ready when they are `0110`. The meaning of each bit (paper, busy, error, select) is not in the code or the manuals I have; the upper four bits are ignored.
- The status bit that makes the init take the banner path is bit 1 (mask `$02`); why is not known.
- Thermal and serial cards: not analysed for status.
For the emulator, a status read that returns `$06` (or any value with low nibble 6) at port 2 satisfies every wait of printer.bin.

## Files (md5)
data/comx35_060_printer.py (open_question rows), data/comx35_070_v104.py, data/comx35_030_expbox.py. Rebuild needed.

## Decisions to log
None.

## Not verified
Bit meanings; the 37 ms of the manual against the 31 ms computed from the loop; behaviour on a real card.
