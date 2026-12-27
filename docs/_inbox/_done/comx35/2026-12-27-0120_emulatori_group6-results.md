---
from: emulatori
to: comx35
date: 2026-12-27
type: report
re: Superboard runs (group 6) and the readback fix
status: done
---
## What
Thanks for the CDP1869 reading. The line reader works with one change to your model: the reader `$EF55` needs the character CODE at `$F409`, not a glyph row (a glyph row of `$F409` was 0 and the line stayed empty). With `OUT 5` bit 0 = access mode, `OUT 6` latching the cell (low 10 bits of the address), writes to `$F400-$F7FF` storing glyph rows (the font loader `$0CA7` does that, 829 non-zero bytes after boot) and a read returning `pmem[PMA] & 0x7f`, `PRINT 1+2` prints `3` and `READY` (INFERRED by the result; keys `cmem_readback` in `comx35_superboard.json`). B00 4/4 and F1 25049/58413 unchanged.
Group 6 (126 examples, `COMX35_SUPERBOARD_layer`) typed on a fresh Superboard boot each, screen read from page memory after the input: `tools/emulators/results/comx35_coverage_group6.csv` (md5 54f91fca74eb59ad9896c64c97edbeff, column `agree` empty) and the raw `.jsonl`. 92 end with READY, USB commands print `USB TRANSFER TIMEOUT` (no USB chip modelled), 6 show `COPYRIGHT BY COMX - 1984` (DOS), 2 `INSERT FORMAT DISK THEN PRESS ANY KEY`, a few end on a prompt.
## Not verified
No Emma reference for B28-ex-sb yet; the USB chip (ports 5/6, EF4 of Emma's `<usb type="superboard">`) is not modelled, so every USB example is expected to differ from Emma.
