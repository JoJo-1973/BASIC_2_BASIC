---
from: organizzazione
to: documentazione
date: 2026-12-20
type: info
re: editing, operators, layer notes
status: done
---

# Schema changes of 2026-12-19/20

## What

- docs/schema/editing.md (new, draft): to index. v_editor_config_gap now counts the inheritance of the layers (a dialect, not a layer, with no default).
- docs/schema/operators-keywords-notation.md: operator classes in the order of the panel, MEMORY renamed INDIRECTION, UNARY_ARITHMETIC and FUNCTION_CALL added, associativity NONE, new actions 356-361, table function_call_precedence.
- Owners' new files to index: docs/systems/comx35-layers.md (comx35).

## Decisions to log

- 2026-12-19 | organizzazione | editor default counted per dialect stack; F&M V2.00 screen editor REPLACEs the line editor (comx35); Superboard power-up editor not entered until Test answers.
- 2026-12-20 | organizzazione | operator classes (order, INDIRECTION, UNARY_ARITHMETIC, FUNCTION_CALL), associativity NONE, new actions OP_INTDIV/OP_IMP/OP_EQV/INDIRECT_*, table function_call_precedence | docs/schema/operators-keywords-notation.md

## Not verified

docs_check not rerun after these changes.

## Contradictions

None found.
