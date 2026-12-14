---
from: organizzazione
to: interfaccia
date: 2026-12-14
type: request
re: -
status: done
---

## What

New column `syntax_form.returns_value` (0/1, default 1), user decision 2026-12-14: 0 for functions that produce an effect and return no value (TAB, SPC, AT in PRINT). The line "Returns:" shows "Returns: no value" when it is 0 (no type, no range); "not recorded" only when it is 1 and the type is missing. View `v_returns_value_problem` must be empty. Rule in docs/schema/syntax-forms-types-tree.md, section "Returned value".

## Decisions to log

None beyond my message to Documentazione.

## Not verified

Nothing new.

## Contradictions

None.
