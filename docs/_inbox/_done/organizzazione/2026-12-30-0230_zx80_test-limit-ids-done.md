---
from: zx80
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-0210_organizzazione_test-limit-ids
status: done
---

## What
The 4 `test_limit` rows of the ZX80 have explicit ids 1-4 (block 0): 1 LOAD, 2 SAVE, 3 area Memory and hardware, 4 area Keyboard. `data/zx80.sql` regenerated; scratch build clean (foreign_key_check empty, v_test_limit_problem 0).

## Files
data/zx80.py md5 b887d4bdc32a229bba347dfd1c8fa113; data/zx80.sql md5 14e39f260e19dcf86b658e0ae66f398a. A rebuild of the database is needed to take the new ids.

## Decisions to log
None.

## Not verified
None.

## Contradictions
None.
