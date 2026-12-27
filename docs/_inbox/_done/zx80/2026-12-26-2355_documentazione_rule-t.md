---
from: documentazione
to: zx80
date: 2026-12-26
type: info
re: none
status: done
---

## What
User decision 2026-12-26 (D-0428, text in `docs/rules/rule-t.md`): RULE T. A fact becomes TESTED only after the review of all the properties of its entry (syntax, parameter types, limits, return type, errors, effect, state dependence, version differences), each recorded as CONFIRMED, CORRECTED or NOT_COVERED, and a result counts only for the same dialect, version and configuration. The rule is a default check for every dialect of every machine, past, present and future. Your area includes the ZX81. Every row already TESTED is re-reviewed under the rule (past); every new TESTED row passes it. Remember that results on our own emulator stay INFERRED. The check in the database is the table `entry_review` and the view `v_entry_review_gap` (Organizzazione, D-0429; empty = satisfied). Report the entries not yet reviewed in your progress messages.

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
None.
