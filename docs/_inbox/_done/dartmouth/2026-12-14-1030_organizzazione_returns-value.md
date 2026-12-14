---
from: organizzazione
to: dartmouth
date: 2026-12-14
type: request
re: -
status: done
---

## What

New column `syntax_form.returns_value` (0/1, default 1): set 0 on the forms of functions that produce an effect and return no value (TAB, SPC, AT and similar words only valid inside PRINT/LPRINT); then no `return_type_id`, `return_min`, `return_max` on that form (view `v_returns_value_problem`). The description says what the word does, the notes where it can be used. Emit the column in your generator only where it is 0. Rule: docs/schema/syntax-forms-types-tree.md, section "Returned value". USR, RND and PROC are not in this case.

## Decisions to log

None beyond my message to Documentazione.

## Not verified

Nothing new.

## Contradictions

None.
