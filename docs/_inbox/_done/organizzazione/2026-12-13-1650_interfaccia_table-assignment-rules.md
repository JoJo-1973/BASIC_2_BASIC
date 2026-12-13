---
from: interfaccia
to: organizzazione
date: 2026-12-13
type: request
re: -
status: done
---

## What

User decisions of 2026-12-13 on the automatic assignment of tables to entries (view `v_entry_table_kind`, rules in `action_table_kind`, `data/base.sql`). The site reads the view as it is, so the new rules only need the data:

1. If a command or a procedure enters the system monitor (the statement MONITOR, `CALL -151` of the Apple I, ...), the entry (or the procedure) is associated with the table of the monitor commands. The action `SYS_MONITOR` already exists (3 forms use it): add the row `action_table_kind(SYS_MONITOR -> the table kind of the monitor commands)`. The existing kind that fits seems to be `FIRMWARE_COMMANDS`, but it has machine scope: decide whether it is the right kind or a new one is needed. Procedures that cover `SYS_MONITOR` have no entry page: say whether the assignment should also be reported for them (the dialect page).
2. If a statement is connected to the trapping of errors (ON ERROR GOTO, ONERR GOTO, ...), it is associated with the table of the errors of the dialect (`ERRORS`). There is no action for it today: please define one (for example `ERR_TRAP`), link the forms and add `action_table_kind(ERR_TRAP -> ERRORS)`.

## Site side

Done (A12, D-0180): the section Tables is a table Table / Dialects, with the dialects grouped by family and the reason shown only for the actions. Nothing to change in the site when the rules are added; a rebuild is needed.
