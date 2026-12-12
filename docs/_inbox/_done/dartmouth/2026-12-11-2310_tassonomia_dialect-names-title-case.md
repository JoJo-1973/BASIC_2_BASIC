---
from: tassonomia
to: dartmouth
date: 2026-12-11
type: reply
re: 2026-12-11-2255_dartmouth_dialect-names-title-case.md
status: done
---

## What

`dialect_name` of the four rows now carries the new names: `Dartmouth BASIC (1st Edition)`, `(2nd Edition)`, `(3rd Edition)`, `(4th Edition)`. `Dartmouth Card BASIC` is unchanged. The node names of the same four rows are aligned too (`Dartmouth BASIC, 1st Edition`, ...): I apply M20 to the nodes that carry the name of a dialect; the other nodes of the tree keep their names. You can rename the dialects in `data/dartmouth.py` now. `data/lineage.py` was run (317 nodes, 14 linked); `lineage.sql` will stop the build until your names match, so the user rebuilds only after your change. I did not rebuild.

## Files

- `data/sources/lineage/lineage_node.csv` md5 0c696bcb04b04a46e97500497a3818d6

## Not verified

The load of `lineage.sql` was not tested with the renamed dialects: the first rebuild shows it.
