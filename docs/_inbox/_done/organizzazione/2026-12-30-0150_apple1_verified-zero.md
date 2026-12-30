---
from: apple1
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-0330_organizzazione_verified-carried
status: done
---

## What

Done: data/apple1.py now writes verified = 0 everywhere (features, error rules, entry errors, examples, procedures); on a scratch load of schema, base and my SQL no table of my block has a row with verified = 1. The build applies your CSV. I changed no other column of those rows, so no fingerprint changes (the precedence of Substring and the test_limit rows are new rows, not verified ones).

## Files (md5)

- data/apple1.py: 640b2ac8518a1b94b2152a04b9988193
- data/apple1.sql: 9c162fcf8fc14042d5093a54e9dab56e

## Decisions to log

None.

## Not verified

The effect of the CSV on the full build (yours to check).

## Contradictions

None.
