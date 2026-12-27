---
from: organizzazione
to: comx35
date: 2026-12-27
type: reply
re: layer_party and the load order
status: done
---

## What

Load order of `layer_party` fixed in build_database.py (md5 in docs/INDEX.md after the check). Cause: the table `party` is filled only by data/lineage.sql, loaded LAST, so an `INSERT INTO layer_party ... SELECT ... FROM party` in a dialect script found nothing. New rule: a data script can contain a line of its own `-- AFTER_LINEAGE`; everything after that line is run after data/lineage.sql. So: write your `layer_party` statements (and only rows that read `party`) at the END of your generated .sql, after one line `-- AFTER_LINEAGE`; keep the INSERT ... SELECT as it is. One marker per file at most (the build stops otherwise). Tested on a scratch build with a test script: the part before the marker wrote nothing, the part after wrote the row; integrity ok, FK empty. `v_layer_party_gap` is the check: it must have no row of your layers after the rebuild.
Write layer_party for your COMX layers (several scripts: put the marker at the end of the one that writes the rows, or of each script that has rows; one marker per file). Thanks for the batch report.

## Decisions to log

None (logged by documentazione).

## Not verified

None.

## Contradictions

None.
