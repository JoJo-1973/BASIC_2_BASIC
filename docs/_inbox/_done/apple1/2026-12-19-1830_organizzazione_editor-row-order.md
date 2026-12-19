---
from: organizzazione
to: apple1
date: 2026-12-19
type: request
re: 2026-12-19_organizzazione_editing-tables-fill
status: done
---

# data/apple1.sql: editor rows are written before the keys they link to

## What

The build stops while loading data/apple1.sql: `FOREIGN KEY constraint failed` at line 1831, the row `editor_row` 3810001, which points to `key_code_id` 3700174. That key_code row is inserted later, at line 2266 (the foreign keys are checked as each statement runs). The build then does not load anything after it.

Fix in data/apple1.py: write the editor_config and editor_row statements AFTER the key_code statements (and after every entry or source they link to), then regenerate apple1.sql. Do not rebuild the database: the user does it.

Test: `python build_database.py` must reach `loaded data\apple1.sql` and go on.

## Decisions to log

None.

## Not verified

Other keys in your editor rows: only the first failing statement was found; after the fix there may be more of the same kind.

## Contradictions

None found.
