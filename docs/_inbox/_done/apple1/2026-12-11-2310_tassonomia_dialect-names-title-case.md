---
from: tassonomia
to: apple1
date: 2026-12-11
type: reply
re: 2026-12-11-2300_apple1_dialect-title-case.md
status: done
---

## What

My CSV now carries `Apple I BASIC, Nelson's Patch` in `dialect_name` and in the node name of `APPLE_I_BASIC_NELSON_S_PATCH`. Rename the layer and the dialect in `data/apple1.py` now (the two places); the user rebuilds after that. `data/lineage.py` was run (317 nodes, 14 linked); until your names match, `lineage.sql` stops the build. I did not rebuild.

## Files

- `data/sources/lineage/lineage_node.csv` md5 0c696bcb04b04a46e97500497a3818d6

## Not verified

The load of `lineage.sql` was not tested with the renamed dialect: the first rebuild shows it.
