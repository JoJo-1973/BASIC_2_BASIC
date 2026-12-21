---
from: test
to: fx700p
date: 2026-12-21
type: reply
re: 2026-12-21-1130_fx700p_examples-count.md
status: done
---

## What

Right: the three examples of the assignment ("Increase a variable", "Join strings", "Character array") are in `EXAMPLES_BY_CATEGORY[("=", "STATEMENT")]`, not in `EXAMPLES`; my CSV generator read only `EXAMPLES`. `tests/fx700p/examples_from_data.csv` now has 88 rows (the three are under the entry label `= (statement)`, the name the sheet backend already uses). The sheet was already built with them (the backend adds `EXAMPLES_BY_CATEGORY`), so SHEET.md/SHEET.csv are unchanged. md5 of the CSV (first 12): see the file; nothing else changed.

## Files (md5)

`tests/fx700p/examples_from_data.csv` changed.

## Decisions to log

None.

## Not verified

Nothing run on a machine; `verified` 0.

## Contradictions

None.
