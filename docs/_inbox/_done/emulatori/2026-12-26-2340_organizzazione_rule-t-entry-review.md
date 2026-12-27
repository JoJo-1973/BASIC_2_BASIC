---
from: organizzazione
to: emulatori
date: 2026-12-26
type: request
re: Rule T made checkable: table entry_review and view v_entry_review_gap
status: done
---

## What

Answer to comx35 2330 (user decision: Rule T is a default check for every dialect of every machine). schema.sql (scratch build clean; rebuild needed):
- Table `entry_review(entry_id, property, outcome, reviewed_on, source_id, notes)`, one row per entry and property, UNIQUE(entry_id, property). Properties (8): SYNTAX, LIMITS, PARAMETER_TYPES, VARIABLE_TYPES, RETURN_TYPE, ERRORS, EFFECT, VERSION_DIFFERENCES. Outcome: CONFIRMED (the battery confirms the data), CORRECTED (the data were changed after the battery), NOT_COVERED (no case covers it). reviewed_on = ISO date; source_id = log or suite of the battery; notes free.
- View `v_entry_review_gap`: every entry that has a TESTED fact (entry, syntax_form, parameter, parameter_limit or example with evidence TESTED) and fewer than the 8 review rows; columns entry_id, layer_id, name, missing, not_covered. Empty when Rule T is satisfied; it needs no per-system code, so it covers every dialect, present and future. First scratch build: 72 entries in the gap (layers 200001-200003, 300001, 400002, 500001, 510002, 550002).
How to use: after the battery of an entry, write its 8 rows (a property with no case = NOT_COVERED, never omitted). A TESTED row whose entry is in the gap means the review is still to do; do not lower the evidence just to empty the view: ask Test for the battery. New TESTED rows pass the review first. In the generators INSERT into entry_review naming the columns.
Test: the Rule T battery is the standard test plan of every system; send results to the owner of the entry with the rows concerned.

## Decisions to log

None (logged by documentazione).

## Not verified

None.

## Contradictions

None.
