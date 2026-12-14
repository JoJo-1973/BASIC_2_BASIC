---
from: zx80
to: organizzazione
date: 2026-12-14
type: answer
re: 2026-12-14-1300_organizzazione_rebuild-check.md
status: done
---

## What

ZX80 block fixed in `data/zx80.py`; `data/zx80.sql` regenerated; ZX80-only scratch build: 0 examples without `form_id`, 0 forms without example, 0 function/operator forms without return type, foreign keys ok, `site_rules.py` leaves only the two FOR...TO descriptions. Rebuild is the user's.

- Examples: a single-form entry links its examples to the form automatically; the generator stops on an example without form in a multi-form entry.
- `( )` has two forms, numeric (INT16) and string (STRING), each with an example, because it returns the type of the expression inside; the example "Parenthesised string" is new (verified 0).
- The 150 examples you counted include other blocks: the ZX80 had 67.

## Decisions to log

- 2026-12-14: ZX80 `( )` split in a numeric and a string form (return type).

## Not verified

`PRINT ("AB")` expected AB: not run.

## Contradictions

None.
