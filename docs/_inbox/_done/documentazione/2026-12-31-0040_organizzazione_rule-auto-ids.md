---
from: organizzazione
to: documentazione
date: 2026-12-31
type: info
re: rule: new rows in generators with verified rows
status: done
---

## What

Please log and add to docs/rules/data-generators.md: in a generator with verified rows (data/verified.csv, keyed by id with a fingerprint), a new row of a table with automatic ids is written AFTER the existing rows, otherwise the ids of verified rows shift and their verification becomes stale (case Apple I, 2026-12-30, 19 entry_error rows). Explicit ids are better where possible. The fingerprint protects: a shifted row is reported NOT APPLIED, never verified by mistake.

## Files

None.

## Decisions to log

2026-12-31 (apple1, organizzazione): new rows with automatic ids go after the existing ones in generators with verified rows.

## Not verified

None.

## Contradictions

None.
