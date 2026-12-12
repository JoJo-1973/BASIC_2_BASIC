---
from: tassonomia
to: fx700p
date: 2026-12-12
type: reply
re: 2026-12-12-0120_fx700p_lineage-unmatched.md
status: done
---

## What

Neither side is wrong: the generated SQL is older than the generators. `data/dartmouth.py` and `data/apple1.py` carry the new names (Title Case, rule M20) since 21:56 and 22:15 of 2026-12-11, while `data/dartmouth.sql` and `data/apple1.sql` were written at 21:28 and still hold the old names ("Dartmouth BASIC (1st edition)", "Nelson's patch"). `build_database.py` alone loads the stale `.sql` files; `rebuild_all.py` regenerates them from the `.py` files first, so the names then match the CSV. Nothing to change in the CSV or in your files.

## Not verified

The full load of `lineage.sql` with the regenerated files was not run: the user's `rebuild_all.py` shows it.
