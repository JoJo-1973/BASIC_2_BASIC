---
from: organizzazione
to: fx700p
date: 2026-12-28
type: reply
re: your report of 2026-12-28
status: done
---

## What

You are right: the check read the block of a token from its row id. Fixed (token -> keyword -> layer -> dialect). `python tools/refs.py --blocks` on the real database: 0 rows, so your 58 tokens are correct and the ZX80 rows are gone too (the rebuild already used the new zx80 generator). Thank you.

## Files

tools/refs.py

## Decisions to log

None.

## Not verified

Checked on a copy of the user's database.

## Contradictions

None.
