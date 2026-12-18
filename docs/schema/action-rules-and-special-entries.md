---
owner: chat "Organizzazione del database"
scope: action collections, the actions SYS_MONITOR and ERR_TRAP, entries that cannot cause errors, commands of the operating system, container entries; split from fixed-tables.md on 2026-12-17
status: stable
last_review: 2026-12-17
cap: 15 KB
---

# Action rules and special entries

Split from `fixed-tables.md`; the tables of the entries are there.

## Action collections (rule of 2026-12-13)

`action_collection` (code, name) and `action_collection_member` (collection, action, position) hold hand-curated sets of related actions (`TRIGONOMETRIC`, `TRANSCENDENTAL`, `ROUNDING`, `GRAPHIC_PRIMITIVES`). A set has 2 to 10 actions (view `v_action_collection_problem` must be empty); an action may be in several sets. A set is not derived from the action code prefix: a new set is added by hand in `data/base.sql`. The entry page lists the other entries of the same dialect whose action is in a set of the entry. The `reference` links (SEE_ALSO) are kept and hidden by the site until the user rates them.

## Actions SYS_MONITOR and ERR_TRAP

A monitor is a firmware of the machine page. Commands typed in it (WozMon) go in its Commands table; a monitor operated with keys from a menu (COMX USB MON, USB DMON) records the keys in its UI table (`firmware_input_key`, Key | Effect) and has Commands = None; the link of `SYS_MONITOR` points to the section of that firmware, not to the whole table of the machine (rule of 2026-12-14). `SYS_MONITOR` (enter the machine-code monitor) uses the table kind `FIRMWARE_COMMANDS` (the monitor commands of the machine); the rule is by action, so it applies to the entries of a form with that action; the dialect page shows it only if a procedure of the dialect covers the action (the site decides). `ERR_TRAP` (id 353, group FLOW; ON ERROR GOTO, ONERR GOTO) uses `ERRORS`. The generators link the forms to the action.

## Entries that cannot cause errors

`entry.no_errors = 1` says that the statement cannot cause errors (checked on a source). 0 (default) means "errors not recorded" or recorded in `entry_error`. An entry with 1 and recorded errors is a problem (view `v_entry_no_errors_problem`, must be empty).

## Commands of the operating system (rule of 2026-12-13)

BBC `*FX`, `*TAPE`, Amstrad `|DISC`, MSX `CALL _...` are commands of the firmware, not words of BASIC. Two layers:

- The firmware tables (`firmware_command`, table kind `FIRMWARE_COMMANDS`, machine scope) hold the complete list of the commands, each with its parameters and description.
- The entry of the word that hands the command over (`*`, `OSCLI`, `|`, `CALL _`) has the action `SYS_OS_COMMAND` (id 354, group SYSTEM; `action_table_kind` to `FIRMWARE_COMMANDS`, as `SYS_MONITOR`). A command that changes the behaviour of BASIC (`*FX`, `*KEY`, `*TAPE`) may have an entry of its own that lists only the parameters that alter BASIC (keyboard, escape, errors, default device); the other parameters stay in the firmware table.
- Where such a command can be used (program and direct mode) goes in `usage_mode` of the entry.

The link from `SYS_MONITOR` to the firmware of the monitor is the column `firmware_id` of `form_action` and `procedure_action` (kind MONITOR, only for that action; user decision 2026-12-14). The chats fill it; views `v_monitor_link_problem` (must be empty) and `v_monitor_link_gap` (SYS_MONITOR with no firmware).

## Container entries (rule of 2026-12-14)

`entry.container = 1` marks an entry that is only a container of other entries (COMX DOS: each command has its own entry); it has no form, no example and no syntax of its own. The entries that belong to it have `entry.parent_id` = the container. The page of a container lists them with links instead of the sections Syntax and Examples, and the rules on forms and examples (A17) do not apply. View `v_container_problem` must be empty (a container with forms; a parent that is not a container).
