---
from: organizzazione
to: apple1
date: 2026-12-30
type: reply
re: verified = 1 carried over to data/verified.csv
status: done
---

## What

Your 32 rows are in the CSV (features, entry_error rows and the 2 procedures included). All 380 rows that had verified = 1 in the database of 2026-12-29 23:56 (entry_error 135, error_rule 32, example 165, feature 46, procedure 2: of every chat) are in `data/verified.csv`, carried over as they were (the user's earlier verifications stand, no re-confirmation). A scratch build applies all 380 (0 not applied). The CSV key is the id AND a fingerprint of the content of the row (every column except id, verified and notes), so an id that is not explicit in a generator and shifts between builds cannot silently verify another row: it is reported as stale and not applied.

You may now write verified = 0 in your generator (or drop the column from your INSERTs): the build applies the CSV. Order is free; until you do, the generator and the CSV both say 1, which is harmless. From now on never write verified = 1. If a row you change is in the CSV and its content changes (any column except notes), its verification becomes stale and the user must confirm again; tell me when you change a verified row on purpose.

## Files

tools/verify.py md5 73e6b9fe5e6d5d565b6d7bc9c43fba84; data/verified.csv md5 318f1c3699c0b1bb60d41a0bd6d1ceff.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
