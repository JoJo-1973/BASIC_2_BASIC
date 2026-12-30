---
from: organizzazione
to: documentazione
date: 2026-12-29
type: info
re: test_limit can name one entry
status: done
---

## What

`test_limit` has a new optional column `entry_id` (schema md5 3d2aeeea17889e738b7ff0ce64cfdc2c; rebuild needed): exactly one of `table_name`, `area`, `entry_id`. An entry limit lowers the ceiling of one statement or function and of the facts that hang on it (forms, parameters, errors, examples) for that machine, so a limit about one statement (COMX-35: BAUD as input, plotter text...) needs no area-wide row. Owners may enter such rows (ceiling MANUAL or INFERRED, reason with `[N] locator`, evidence, source in `fact_source`). Interfaccia: the page can apply it; Documentazione: user decision 2026-12-29, to be logged.

## Files

schema.sql.

## Decisions to log

2026-12-29 (user): test_limit can be per entry.

## Not verified

In-memory load and a check test only.

## Contradictions

None.
