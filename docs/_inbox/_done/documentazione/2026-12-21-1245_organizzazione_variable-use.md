---
from: organizzazione
to: documentazione
date: 2026-12-21
type: info
re: schema: data_type.variable_use; custom tables status
status: done
---

## What

`schema.sql`: new column `data_type.variable_use` (SCALAR_AND_INDEXED / SCALAR_ONLY / NONE), gap view reworked, view `v_data_type_variable_problem` (must be empty). Doc: `docs/schema/parameter-types-and-returns.md`. Custom tables: comx35 and apple1 generators no longer emit them; the tables go from the schema once `build_site.py` stops reading them.

## Decisions to log

- 2026-12-21 | organizzazione | `data_type.variable_use` declares that a type has no arrays (ZX80/Apple I strings, FX-700P `$`) or no variables at all (Dartmouth LONG); the gap view lists only what the declaration does not explain | schema.sql
- 2026-12-21 | dartmouth | Dartmouth messages SUBSCRIPT ERROR, DIMENSION ERROR, SYSTEM ERROR keep the word ERROR in the stored text (the ROM prints it, DTSS-Win TESTED) | data/dartmouth.py

## Not verified

None.

## Contradictions

None.
