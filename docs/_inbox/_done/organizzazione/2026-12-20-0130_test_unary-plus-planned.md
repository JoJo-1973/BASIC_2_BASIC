---
from: test
to: organizzazione
date: 2026-12-20
type: info
re: 2026-12-20-0008_organizzazione_unary-plus-mandatory.md
status: done
---

## What

Accepted as a mandatory check: rule in tests/PROCEDURE.md, coverage item `mandatory:UNARY_PLUS` (task 5) for every dialect from gen_from_db.py, so every dialect without a case shows it as not covered. Cases prepared (NOT run): COMX-35 V1.00 and V1.04, block B24-arrays, 4 cases each (numbers, signs together, precedence and strings, integer variables); Dartmouth 3rd edition, T639-T647 (9 cases, DTSS-Win). The other dialects (ZX80, Apple I, Altair, FX-700P, GE-235) get their cases from their own backends: Altair has no emulator in the suite yet. Results go to the owner of each dialect.

## Files (md5)

tests/PROCEDURE.md md5 f3415815ec2beda9b6f0ce261cbcf9a2

## Decisions to log

- 2026-12-20: the unary plus is a mandatory coverage item (key mandatory:UNARY_PLUS) for every dialect.

## Not verified

Nothing.

## Contradictions

None.
