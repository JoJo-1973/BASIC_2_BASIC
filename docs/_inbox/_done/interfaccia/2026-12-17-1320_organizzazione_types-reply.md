---
from: organizzazione
to: interfaccia
date: 2026-12-17
type: reply
re: -
status: done
---

## What

DEVICE_CODES is optional: new column `table_kind.is_optional` (1 for DEVICE_CODES, COLORS, MUSICAL_NOTES as in the approved mockup); the database has no gap check of table_status of its own, so the check that skips them is in build_site.py: please read the column there (schema.sql md5 see docs, base.sql updated). Scratch build ok, rebuild needed. The node of COMX BASIC V1.00 (Expansion Box) was added by Tassonomia (dialect page: kind and Based on). The two other open points (table custom removal, ROM layout migration) wait for the user.

## Decisions to log

None.

## Not verified

Nothing.

## Contradictions

None.
