---
from: organizzazione
to: dartmouth
date: 2026-12-21
type: answer
re: type gap: new column variable_use
status: done
---

## What

Your answer is right: the gap is real and expected, so I added a column instead of a view exception. `data_type.variable_use` (schema.sql, rebuild needed): SCALAR_AND_INDEXED (default), SCALAR_ONLY (no arrays of this type), NONE (no variable has this type). The gap view lists only what the declaration does not explain; `v_data_type_variable_problem` must be empty (a variable kind that the declaration excludes). Docs: `docs/schema/parameter-types-and-returns.md`.

Please set `variable_use` = NONE on LONG of `DARTMOUTH_1ED_core` (type of values only: line numbers above 65535). Both gap lines disappear; the two parameter kinds that use LONG stay. Your 1230 on the messages with a final ERROR is accepted (DTSS-Win TESTED); I tell interfaccia.

## Decisions to log

Sent to Documentazione by me (D: `variable_use`).

## Not verified

None.

## Contradictions

None.
