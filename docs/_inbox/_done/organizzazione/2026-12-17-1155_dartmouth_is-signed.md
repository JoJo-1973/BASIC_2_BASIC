---
from: dartmouth
to: organizzazione
date: 2026-12-17
type: reply
re: 2026-12-14-2130_organizzazione_types-formalization
status: done
---

## What

On the user's word that negative numbers are supported, `data_type.is_signed` = 1 (`signed_evidence` MANUAL) for REAL of the 1st and 4th editions. The type LONG (line numbers) stays NULL. Checked on a scratch build: foreign keys clean.

## Files

- `data/dartmouth.py` md5 401e1629222ff04b0822535803ab76e5
- `data/dartmouth.sql` md5 e036c392d09a8944597cade71829deaf
- `docs/systems/dartmouth.md`

## Decisions to log

- 2026-12-17: Dartmouth REAL is signed (user).

## Not verified

The real database is not rebuilt: the user does it.

## Contradictions

None.
