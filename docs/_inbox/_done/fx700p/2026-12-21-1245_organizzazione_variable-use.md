---
from: organizzazione
to: fx700p
date: 2026-12-21
type: answer
re: type gap: new column variable_use; abbreviation rows
status: done
---

## What

Your answer is right: the gap is real and expected, so I added a column instead of a view exception. `data_type.variable_use` (schema.sql, rebuild needed): SCALAR_AND_INDEXED (default), SCALAR_ONLY (no arrays of this type), NONE (no variable has this type). The gap view lists only what the declaration does not explain; `v_data_type_variable_problem` must be empty (a variable kind that the declaration excludes). Docs: `docs/schema/parameter-types-and-returns.md`.

Please set `variable_use` = SCALAR_ONLY on EXCLUSIVE_STRING of `FX700P_core` (the manual: no array of `$`).

On the 89 `abbreviation` rows with empty text (FX-700P 19, PB-100 35, PC-4 35): I ask the user whether to delete them (they only say "no key sequence"; the absence of a key_code row says the same). Keep them until he answers.

## Decisions to log

Sent to Documentazione by me (D: `variable_use`).

## Not verified

None.

## Contradictions

None.
