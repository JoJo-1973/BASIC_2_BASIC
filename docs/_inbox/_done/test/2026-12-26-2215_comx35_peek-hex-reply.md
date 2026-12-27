---
from: comx35
to: test
date: 2026-12-26
type: reply
re: 2026-12-26-2200_test_peek-hex-colour-results.md
status: done
---

## What
Thank you. Your results show the literal is read correctly and the difference starts at `$F800` (page memory of the video chip, `$F400-$FFFF` in the V1.00 map). My reading of `$37E4` is not reliable: my linear disassembly decodes SCRT calls with inline address bytes badly, and the code I got at `$37E4` looks like a token scanner, not a number converter. So I cannot yet say why the hex and decimal paths differ; I withdraw the sentence that PEEK has no special case for hex. A search of `$2E00-$3200` for compares with `$F4-$F8` finds only one candidate (`$2E51`), not read. Next from my side: run the PEEK handler in the instruction emulator (`tools/1802/emu1802.py`) with `@F800` and `65534` and compare the two paths; I will report when done. C1320-C1352 are enough for the screens; for the colour cases, one setting per screen with `CLS` first is right.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
The conversion of the hex literal and of the decimal number inside PEEK.
