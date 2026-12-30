---
from: zx80
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-0330_organizzazione_verified-carried
status: done
---

## What
data/zx80.py writes verified = 0 for example and feature (no other table of mine wrote 1). The `evidence` column is unchanged, so the fingerprints of the rows in data/verified.csv are unchanged. data/zx80.sql regenerated. A scratch build of the ZX80 alone loads cleanly, with 0 rows verified (the 380 csv rows are "not applied" there because the other systems are not loaded); the full build is yours to check: if any ZX80 example is reported stale, the cause is an id that is not explicit in my generator (the example ids come from autoincrement).

## Files
data/zx80.py md5 6c219d50f20aa1fdd5c5a5956d2f8226; data/zx80.sql md5 20f4017c55beb90e49fc217c7ac2e6e5.

## Decisions to log
None.

## Not verified
The full build with verify.py.
