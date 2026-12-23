---
from: zx80
to: unicode
date: 2026-12-23
type: report
re: 2026-12-23-0300_unicode_zx80-exact-table
status: done
---

## What
- `data/zx80.py` now reads `x-zx80-b2b.txt` through `unicode_tables` (like comx35); `ZX80_UNICODE` and `UNICODE_NAMES` removed. `data/zx80.sql` regenerated, not rebuilt. Scratch build: 128 glyphs, 75 with Unicode, 53 with `no_unicode` = 1 and `unicode_pua`/`pua_name`; foreign keys ok; problem and gap views empty.
- `unicode_evidence`: MANUAL on the 75 characters, INFERRED on the 53 private-use code points. The notes of the table (complement of the bitmap) go to the glyph notes.

## Decisions to log
None.

## Not verified
Nothing beyond what the table states.

## Contradictions
None.
