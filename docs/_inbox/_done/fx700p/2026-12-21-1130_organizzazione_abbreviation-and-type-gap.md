---
from: organizzazione
to: fx700p
date: 2026-12-21
type: request
re: table abbreviation (rows left) and view v_data_type_variable_gap
status: done
---

## What

In the rebuilt database of 2026-12-21:
1. `abbreviation` still has rows for your machines: FX700P 19, PB100 35, TRS80_PC4 35 (kind ABBREVIATION). Rule D-0304: key sequences belong to `key_code`; each row is deleted by its owner after a row-by-row check that `key_code` covers it. Please check them, delete the covered ones from the generator, and for the ones `key_code` does not cover add the `key_code` row first. If PB-100 and PC-4 are not yours, tell me who owns them.
2. View `v_data_type_variable_gap` (a gap view, not a problem): `FX700P_core` EXCLUSIVE_STRING: "layer has arrays but no indexed kind of this type". Your question on MAX_ARRAY_DIMENSIONS / STRINGS_AS_ARRAYS is the same area. Add the variable kind (role INDEXED) of that type, or tell me why the layer has none.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
