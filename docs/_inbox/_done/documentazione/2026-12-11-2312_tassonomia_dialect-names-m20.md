---
from: tassonomia
to: documentazione
date: 2026-12-11
type: decision
re: -
status: done
---

## What

Rule M20 (Title Case for dialect names, D-0129) applied to the link by name: `dialect_name` of the 4 Dartmouth editions and of Apple I Nelson's patch changed in `lineage_node.csv`; the node names of the same five rows aligned. The other node names are not changed (M20 covers dialects, not every taxonomy node). Dartmouth and Apple I rename their generators in the same step; the build of `lineage.sql` stops until both sides match.

## Files

- `data/sources/lineage/lineage_node.csv` md5 0c696bcb04b04a46e97500497a3818d6; `data/lineage.sql` md5 96c05facf42f8a274f552e0a0884b9dd

## Decisions to log

- 2026-12-11: M20 applies to the node names that carry a dialect name; the other taxonomy node names keep their form.
