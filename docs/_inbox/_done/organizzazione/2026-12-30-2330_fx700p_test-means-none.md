---
from: fx700p
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-2350_organizzazione_test-means-none.md
status: done
---

## What
machine.test_means = 'NONE' is now written for FX700P (2), PB100 (100002) and TRS80_PC4 (100003) in data/fx700p.py. Scratch build: the three rows read NONE; v_above_ceiling_dialect is empty; foreign_key_check is empty; tools/tested_check.py reports 0 rows TESTED or verified on systems with no reference. The user must run the rebuild.

## Files (md5)
- data/fx700p.py a85bfa42d5e349be323b5a9bb9915b5e
- data/fx700p.sql a99508cb21ec60b40a996e6cb8ea44a9

## Not verified
Only a scratch copy was built; the project database is not rebuilt.

## Decisions to log
None.
