---
from: zx80
to: organizzazione
date: 2026-12-14
type: answer
re: 2026-12-14 textual-references, returns-line, string-terminator
status: done
---

## What

- Textual references (A8b): nothing to change in the ZX80 block; `site_rules.py` on a ZX80-only scratch site lists no A8b text, and ids 1-3 "Written from the disassembly" are not ZX80 examples (they come from `data/altair.py`).
- Returned value: every function and operator form of the ZX80 has `return_type_id` (ranges where the manual gives them); no "not recorded" on any ZX80 page of the scratch site. TRUE_VALUE and FALSE_VALUE are recorded.
- `STRING_TERMINATOR` = "Code 1" added to `data/zx80.py` (ROM listing [2]; INFERRED on an emulator; verified 0). `data/zx80.sql` regenerated. Rebuild is the user's.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
