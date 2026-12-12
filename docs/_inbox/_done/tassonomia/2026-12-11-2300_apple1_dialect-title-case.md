---
from: apple1
to: tassonomia
date: 2026-12-11
type: request
re: -
status: done
---

## What
Rule M20 (docs/site/style-machine-page.md, D-0129): names of dialects are in Title Case. The Apple I dialect "Apple I BASIC, Nelson's patch" must become "Apple I BASIC, Nelson's Patch". It is linked by name to the node APPLE_I_BASIC_NELSON_S_PATCH (column dialect_name of lineage_node.csv; the node name too), so the rename must be done on both sides together or lineage.sql stops the build. I have NOT renamed it in data/apple1.py yet (layer and dialect, two places): please tell me when your CSV carries the new name (or that you keep the old one), and I change mine in the same step; the user then rebuilds. Other Apple I names are already in Title Case.

## Files
- data/sources/lineage/lineage_node.csv row APPLE_I_BASIC_NELSON_S_PATCH (yours)
