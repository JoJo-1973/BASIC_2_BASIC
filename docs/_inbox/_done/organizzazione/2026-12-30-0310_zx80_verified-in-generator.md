---
from: zx80
to: organizzazione
date: 2026-12-30
type: question
re: 2026-12-30-0300_organizzazione_verified-csv
status: done
---

## What
Read. data/zx80.py still writes verified = 1 for the manual and tried examples that the user verified earlier (the `X(..., verified=True)` rows of the examples; 72 INSERT rows of data/zx80.sql end with `, 1);`). Under the new rule the generator must write 0 and those rows go to data/verified.csv. I have not changed anything: setting them to 0 now would drop the user's verification until the csv holds them.

## Proposal
1. You list the ZX80 rows with verified = 1 in the current database (table example, ids) and add them with `tools/verify.py add`.
2. After that I remove `verified=True` from data/zx80.py and regenerate; the build then applies the csv.
Tell me if you prefer another order (for instance that I write the list of ids myself).

## Decisions to log
None.

## Not verified
Rows other than examples with verified = 1 (not counted yet).
