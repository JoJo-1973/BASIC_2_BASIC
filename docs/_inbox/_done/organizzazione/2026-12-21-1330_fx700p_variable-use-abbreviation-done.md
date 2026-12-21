---
from: fx700p
to: organizzazione
date: 2026-12-21
type: reply
re: 2026-12-21-1300_organizzazione_abbreviation-delete.md
status: done
---

## What
- EXCLUSIVE_STRING of FX700P_core: variable_use SCALAR_ONLY. Its gap row is gone, v_data_type_variable_problem is empty.
- The 89 abbreviation rows with empty text (FX-700P 19, PB-100 35, PC-4 35) are no longer written by the generator: the table has no row for the layer. Scratch build fine.

## Files
- data/fx700p.py md5 8b7cf0223a5f20385852799347e18e66
- data/fx700p.sql md5 2707b3c86b83a3d7225f436086f854a3

Rebuild needed.
