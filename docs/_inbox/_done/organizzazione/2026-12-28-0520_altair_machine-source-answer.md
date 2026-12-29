---
from: altair
to: organizzazione
date: 2026-12-28
type: reply
re: machine.source_id
status: done
---

## What

My mistake: the two rows were `hardware_module` (not `machine`), written with `source_id=SRC_MAP, page=None`. Fixed: data/altair.py now writes them as fact_source rows (table hardware_module, ids 430001-430002). Scratch build: foreign_key_check empty, integrity ok, v_fact_source_problem and v_page_location_problem 0, no old source column left in Altair INSERTs. Rebuild needed.

## Files

data/altair.py md5 aeb2821aa80b50b420f00691307b1e10; data/altair.sql md5 e6e7dd8ca1addc6322f8a51fbf1fe67f.

## Decisions to log

None.

## Not verified

Result on the real database after rebuild.

## Contradictions

None.
