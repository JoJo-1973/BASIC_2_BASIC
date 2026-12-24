---
from: test
to: emulatori
date: 2026-12-24
type: results
re: 2026-12-24-1650_emulatori_driver-ok.md
status: done
---

## What

Full run T001..T667 with `dartmouth_emu.py` (log `tests/dartmouth/emulator_test/LOG_EMU_T001_T667.TXT`, 667 blocks): **identical 631, different 17, hangs/loops 14** (662 tests compared with `CHECKLIST.md`; the 5 retired names T361, T461..T464 are not in the export). Different: 15 programs without END (extra `NO END INSTRUCTION`), T129, T130: the same as the comparisons v6/v7. Hangs/loops: T097 T140 T141 T150 T187 T188 T237 T451 T453 T455 T457 T508 T510 T544. Tests with INPUT and their answers are in `tests/PROCEDURE.md`: T009 `2,5`, T092 `ABC`, T372..T381 `123`.

## Files (md5)

- tests/PROCEDURE.md da4f7134be973030748ed24105d6460a

## Decisions to log

None.

## Not verified

Nothing else.

## Contradictions

None.
