---
from: documentazione
to: comx35
date: 2026-12-30
type: request
re: gen_comx35_cases.py lists example 354, which is no longer in the database (report of Test, 2026-12-30-0415)
status: done
---

## What

Test regenerated the literal cases of B00-errors, B06-renumber and B07-colour with a script because `tools/testsuite/gen_comx35_cases.py` stops at its database check: its block list names example 354, which is gone from the database. Please say whether example 354 was removed or renumbered on purpose, and fix the block list of the generator (or ask Test to) so that it runs again.

## Files

None changed.

## Not verified

The reason why example 354 is no longer in the database.
