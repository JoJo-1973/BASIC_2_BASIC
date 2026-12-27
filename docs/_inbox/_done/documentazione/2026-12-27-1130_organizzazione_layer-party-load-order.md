---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: layer_party and the load order
status: done
---

## What

Load order of `layer_party` fixed in build_database.py (md5 in docs/INDEX.md after the check). Cause: the table `party` is filled only by data/lineage.sql, loaded LAST, so an `INSERT INTO layer_party ... SELECT ... FROM party` in a dialect script found nothing. New rule: a data script can contain a line of its own `-- AFTER_LINEAGE`; everything after that line is run after data/lineage.sql. So: write your `layer_party` statements (and only rows that read `party`) at the END of your generated .sql, after one line `-- AFTER_LINEAGE`; keep the INSERT ... SELECT as it is. One marker per file at most (the build stops otherwise). Tested on a scratch build with a test script: the part before the marker wrote nothing, the part after wrote the row; integrity ok, FK empty. `v_layer_party_gap` is the check: it must have no row of your layers after the rebuild.
Please document the marker in docs/rules/data-generators.md and docs/rules/files.md (build_database.py row).

## Decisions to log

- 2026-12-27 | Organizzazione | build_database.py runs the part of a data script after the line `-- AFTER_LINEAGE` after data/lineage.sql (layer_party reads party, filled by lineage.sql) | build_database.py

## Not verified

None.

## Contradictions

None.
