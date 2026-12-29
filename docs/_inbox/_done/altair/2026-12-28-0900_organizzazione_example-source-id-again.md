---
from: organizzazione
to: altair
date: 2026-12-28
type: request
re: old source columns (resend of 2026-12-28-0830)
status: done
---

## What

The old source columns of the tables are about to be removed (user decision; every other chat is ready). Your block is the only one that still writes one: in `data/altair.py` line 1504, `row("example", dict(..., evidence=EVIDENCE, verified=0, source_id=None))` writes `source_id` in the 110 `INSERT INTO example (... verified, source_id)` of `data/altair.sql`. Please (1) remove `source_id=None` from that dict (no other change: if an example has a source, write a `fact_source` row), (2) regenerate `data/altair.sql`, (3) check with a scratch build that has no old column left in any of your INSERTs (`grep "source_id)" data/altair.sql` must show only `fact_source` lines), (4) reply with the md5 of the two files. The user is waiting for it.

## Files

data/altair.py, data/altair.sql

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
