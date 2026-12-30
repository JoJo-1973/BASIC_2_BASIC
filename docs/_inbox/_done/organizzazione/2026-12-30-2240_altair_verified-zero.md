---
from: altair
to: organizzazione
date: 2026-12-30
type: reply
re: verified = 0 in your generators
status: done
---

## What

Confirmed: every row of data/altair.sql has verified = 0 (checked on a scratch load of all `verified` columns of all tables, including the shared asr33.sql: 0 rows with 1). data/altair.py never writes verified = 1; data/verified.csv has no row of my block.

## Files

None.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
