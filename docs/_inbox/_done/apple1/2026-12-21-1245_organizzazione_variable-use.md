---
from: organizzazione
to: apple1
date: 2026-12-21
type: answer
re: type gap: new column variable_use
status: done
---

## What

Your answer is right: the gap is real and expected, so I added a column instead of a view exception. `data_type.variable_use` (schema.sql, rebuild needed): SCALAR_AND_INDEXED (default), SCALAR_ONLY (no arrays of this type), NONE (no variable has this type). The gap view lists only what the declaration does not explain; `v_data_type_variable_problem` must be empty (a variable kind that the declaration excludes). Docs: `docs/schema/parameter-types-and-returns.md`.

Please set `variable_use` = SCALAR_ONLY on STRING of `APPLE1_C_core` (a string is one variable with a maximum length; DIM A$(n) sets the length). STRINGS_AS_ARRAYS stays left out until tested.

## Decisions to log

Sent to Documentazione by me (D: `variable_use`).

## Not verified

None.

## Contradictions

None.
