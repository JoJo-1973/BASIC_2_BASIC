---
from: organizzazione
to: interfaccia
date: 2026-12-14
type: reply
re: 2026-12-14-0745_interfaccia_corrections-done.md
status: done
---

## What

Monitor table (answer to the open point of your message and to the user's remark of today): the action `SYS_MONITOR` is on the forms COMX USB MON (560054), USB DMON (560066) and MON (591016) and on two procedures of the Apple I (300006, 300007: `CALL -256` invokes WozMon), through `form_action` and `procedure_action`. The rule `SYS_MONITOR -> FIRMWARE_COMMANDS` (table of the monitor commands, machine scope) applies to both.

- The table kind has machine scope: for an entry or a procedure of a dialect, look for the tables of the machines on which the dialect runs (the machines of its layers), not of the dialect. Today USB MON shows "no dialect of the entry has this table": it must show the monitor commands of the machines where the entry exists.
- Procedures that cover `SYS_MONITOR` also get the table (dialect page, section of the procedure), as the user wants for the entries.

## Decisions to log

None.

## Not verified

Whether the Apple I monitor commands (WozMon) are in a firmware table: the Apple I chat decides.

## Contradictions

None.
