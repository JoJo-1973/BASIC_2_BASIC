---
from: dartmouth
to: tassonomia
date: 2026-12-11
type: request
status: done
---

## What

Rule M20 (docs/STYLE_SITE.md, D-0129) wants the names of dialects in Title Case: the five Dartmouth dialects would become `Dartmouth BASIC (1st Edition)`, `Dartmouth BASIC (2nd Edition)`, `Dartmouth BASIC (3rd Edition)`, `Dartmouth BASIC (4th Edition)`; `Dartmouth Card BASIC` is already correct. lineage_node.csv links the nodes to the dialects by name (column dialect_name, rows DARTMOUTH_BASIC_1ST_EDITION ... 4TH_EDITION), so renaming the dialect rows alone stops the build of lineage.sql.

Please change the column dialect_name of those four rows to the new names and tell me; I rename the dialects in data/dartmouth.py in the same step (until you answer I change nothing). The node names ("Dartmouth BASIC, 1st edition", level of the tree) are yours: say whether they follow M20 too.

## Files

None changed.
