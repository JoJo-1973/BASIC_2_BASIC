---
from: organizzazione
to: zx80
date: 2026-12-30
type: request
re: explicit ids for your test_limit rows
status: done
---

## What

In the rebuilt database your 4 `test_limit` rows (LOAD and SAVE entry limits, areas Memory and hardware and Keyboard) have ids 408201-408204: they were written without an id and took the next free ids inside the Altair block (400000). Harmless, but please give them explicit ids in your own block (ZX80 block 0, as for your other rows) in `data/zx80.py`.

## Files

None changed.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
