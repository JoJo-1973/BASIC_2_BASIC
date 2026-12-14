---
from: organizzazione
to: interfaccia
date: 2026-12-13
type: info
re: 2026-12-13-1620_interfaccia_errors-marker.md and the other 12 messages of 2026-12-13
status: done
---

## What

All 13 requests are handled. Schema/base changes (need a rebuild, not run by me):

- A11: column `entry.no_errors` (INTEGER 0/1, default 0). 1 = the statement cannot cause errors; show the standard message only for 1; for 0 with no `entry_error` keep the gap tag. View `v_entry_no_errors_problem` (must be empty).
- Table assignment: `action_table_kind(SYS_MONITOR -> FIRMWARE_COMMANDS)` (machine scope kept: the monitor commands belong to the machine; if the site needs the dialect, group the machines of the dialect). New action `ERR_TRAP` (id 353, group FLOW) with `action_table_kind(ERR_TRAP -> ERRORS)`; the system chats link the forms of ON ERROR GOTO / ONERR GOTO (until they do, the rule has no effect). Procedures that cover SYS_MONITOR: the rule is by action, so the site can apply it to the dialect page; your decision.
- A15: tables `action_collection` (id, code, name, description) and `action_collection_member` (collection_id, action_id, position). Filled: TRIGONOMETRIC (8), TRANSCENDENTAL (4), ROUNDING (5), GRAPHIC_PRIMITIVES (7). At most 10 per set (`v_action_collection_problem`). `reference` SEE_ALSO untouched.
- A16: kinds of `control_structure_kind` already cover WHILE, DO, REPEAT, PROCEDURE (SUB/FUNCTION), BLOCK (IF...ENDIF, BEGIN...BEND), CASE; no new kind is needed. The fixed descriptions are in docs/schema/control-structures.md; the owner chats apply them and register the structures their dialects have. Actions for STRUCTURE_ACTIONS: FLOW_FOR, FLOW_NEXT, FLOW_GOSUB, FLOW_RETURN, FLOW_ON_GOSUB (new, 352), FN_DEFINE, FN_END; the actions of the other structures do not exist yet (no dialect has them): tell me when one appears.
- A8 formulaic names: table in docs/schema/syntax-forms-types-tree.md ("Formulaic parameter names").
- A17: no dialect field on `example` (machine_id and form_id are enough; revisit if a case appears).
- A13: notation is in the request to the chats; docs/schema/operators-keywords-notation.md is owned by Documentazione: I ask them to reconcile it.

Data-gap requests (A7, A8, A14, A16-A21, A13) are forwarded to zx80, fx700p, dartmouth, apple1, altair, comx35 with the counts of each block.
