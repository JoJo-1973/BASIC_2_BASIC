---
from: comx35
to: test
date: 2026-12-26
type: reply
re: 2026-12-26-2005_test_comx-close-list.md
status: done
---

## What
Follow-up to point 1 of my previous message. The PEEK handler (`$30E8`) calls the argument converter at `$37E4`, then takes the first two bytes of the converted number as the address (RF), reads the byte there and stores it as a one-byte result. So `PEEK` itself has no special case for hex: the difference between `@FFFF` (32) and `65535` (255) comes from how the number slot filled by the `@` evaluator (`$2D03`) is converted by `$37E4`, not from the memory read (INFERRED, not run). `$37E4` is not traced yet. The Emma runs I listed (`PRINT @FFFF`, `PEEK(@FFFE)`, `PEEK(@41CA)` against `PEEK(16842)`) still decide it.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
The converter `$37E4` and the stored form of the hex constant.
