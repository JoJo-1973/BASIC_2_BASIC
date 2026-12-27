---
owner: chat "Organizzazione del database"
scope: syntax trees of firmware commands, firmware access modes (`firmware_access`, `v_firmware_alias`) and how the site shows firmware; split from firmware.md on 2026-12-27
status: stable
last_review: 2026-12-27
cap: 15 KB
---

# Firmware syntax trees and access modes

## Syntax trees of firmware commands

- `syntax_node` and `parameter` take `firmware_command_id` (exactly one owner among form, construct, firmware command: CHECK; root index `ux_root_firmware_command`), so the command trees reuse SEQUENCE, CHOICE, OPTIONAL, REPEAT, LIST, LITERAL, PARAMETER. Node kind `COMMAND` (`command_ref_id`, a command of the same firmware) lets a whole line be a REPEAT of commands; trigger `tr_node_command` requires the command to belong to the same firmware as the tree. `firmware_command.syntax` stays as the original text.
- `parameter_kind` is owned by a layer **or** by a firmware (`firmware_id`, exactly one: the kinds of a monitor do not appear among the BASIC parameter types) and has `radix` (2, 8, 10, 16) and `digits_kept` (only the last N digits typed count, no error: Apple-1 address 4, byte 2). A number typed without a mark is read in `radix`; a base mark (`$`, `%`, `0x`, `&H`, suffix `H`) is a row of `parameter_kind_base_mark` (mark, PREFIX/SUFFIX, radix, case_sensitive): optional when the kind also has a `radix`, required when `radix` is NULL. Two firmware that use the same type (Apple-1 WozMon and ACI) have two identical `parameter_kind` rows.
- State between commands: `firmware_state` (code, name, description, `lifetime` PERSISTENT/LINE/NULL, `initial_kind` VALUE / NOT_INITIALIZED / NOT_STATED and `initial_value` only with VALUE: view `v_firmware_state_problem`, user decision 2026-12-27) and `firmware_command_state` (command, state, access READS/WRITES/READS_WRITES, effect, `evidence`, `source_id`: what is read in a listing and what the user states differ).
- `firmware_language_command` (firmware, `group_name` NULL or e.g. Text / Graphics, `position`, `name`, `syntax`, `description`, `evidence`, source, page): the commands of a pseudo-language that the firmware reads from its input (COMX-35 plotter card PL-80: the Text and Graphics commands read from the printer output). They are not entry points: no `firmware_access`, no actions, no syntax tree. The site lists them in General syntax as a table Command | Syntax | Description grouped by `group_name`. The COMX chat writes the rows.
- `firmware_ignored_code` (firmware, first and last 7-bit code, notes): codes the firmware ignores wherever they come (Apple-1 monitor: every code below `.`, $20-$2D; ACI: only the space). The tree then has no separator. A list separator "space or comma" is a CHOICE of two LITERAL nodes after the item. The greediness of a command (e.g. the write command takes every number up to the end of the line or up to `.`, `:`, `R`) is in the `notes` of the REPEAT node; the mode that changes the meaning of a number is a firmware state. What is not in the tree is an error, described by `error_effect`.
- Errors and warnings of a firmware: rows of `error` with `firmware_id` (see `levels-and-dialects.md`); `firmware_error_command` says which commands raise each one, `firmware_access.error_id` which access ends in it. `error_effect` of the firmware keeps the behaviour (what happens after an error), not the texts of the messages that are rows.
- `firmware_input_key` (firmware, real code with bit 7, effect; the name comes from `code & $7F`).
- Apple I is the first dialect to use them (`docs/systems/apple1.md`).

## Firmware access modes (`firmware_access`, `v_firmware_alias`)

- For the COMX-35 cards: CARD calls <-> CALL addresses, the CALL (@C040,n) selector codes and the aliases between them. One `firmware_command` per routine; one `firmware_access` row per way to call it: `via` CARD (`CARD Pm`, parameter = m), CALL (`CALL (@C070)`, no parameter) or CALL_SELECT (`CALL (@C040,2)`, parameter = n); `syntax` as typed (`UNIQUE (firmware_id, syntax)`); `parameter` and `parameter_last` for a range of codes that behave the same; `outcome`: RUNS (the routine of `firmware_command_id`, mandatory; command and access have the same firmware: composite foreign key), ERROR (error or message in `message`; may name the command that raises it), NOT_ASSIGNED (valid code, no routine: a DUMMY entry; no command), UNDEFINED (behaviour not known; no command); `message` only when the outcome is not RUNS; CARD and CALL_SELECT need `parameter`; `evidence`, `source_id`, `page`. View `v_firmware_alias`: commands with more than one RUNS access (accesses, number of different `via`, syntaxes). It replaces the custom tables COMX35_PRINTER_CALLS and COMX35_PRINTER_PROGRAMS. A command reached only by a token of its own (the USB statements of the Superboard) has no access rows. The data come from the COMX chat.
- Order of the Commands table for a firmware with access modes (user decision, 2026-12-05): first the commands reachable with CARD, by CARD parameter; then those reachable with CALL (@C040,n) without a CARD equivalent, by n; then those reachable only with CALL (@xxxx), by address; then commands with no access. Each command appears once, in the first group it qualifies for; its Syntax cell lists all its RUNS accesses (CARD, then CALL (@C040,n), then CALL (@xxxx)). Firmware without `firmware_access` keeps its order.
- Calls that run no command (ERROR, NOT_ASSIGNED, UNDEFINED) are the table "Calls that run no command" in General syntax, only when there are some. A module with several firmware (printer card: parallel, serial, F&M) has one section per firmware (title = `<module name> – <firmware name>`, or just the firmware name when it already starts with the module name: `build_site.py`, `docs/STYLE_SITE.md` M-series; the first carries description and layer).

## How the site shows them

- Actions table: the entries stay listed as links; a procedure adds a **P** mark, a firmware command an **F** mark (a cell with only marks is not hatched); name and machine in the tooltip, `~` after the letter = partial.
- Entry page and translator: procedure = name, numbered steps (at most 4) or only its description if `MENTION_ONLY`, "to verify" if `verified` = 0, link to the "Procedures" panel (`#procedures`) of the dialect page; firmware command = name, syntax as code, firmware, machine, evidence mark, link to the "Firmware commands" table (`#firmware`) of the machine page. The search index has "Procedure" and "Firmware command" items. The Diagnostics (Gaps) list procedures with `verified` = 0 and firmware commands without `evidence`.
- Machine page: one section per firmware with the fixed sub-sections Description, UI, General syntax, Commands (empty = "None"): `docs/site/machine-page.md`. The earlier design with a "Grammar of the line" section, Value types, State matrix and rebuilt-syntax boxes was replaced on 2026-12-05 (the templates no longer contain it). Diagnostics: firmware commands without tree, value types without notes, states without lifetime, firmware without `parse_mode`.
- Needs `python build_site.py`; the database must contain the data (`rebuild_all.py`).

- `firmware_rom_area`: the areas of the ROM image of a firmware: `file_offsets`, `cpu_address`, `contents`, `notes`, `evidence`. The machine page builds its ROM table from it (it replaces the custom table COMX35_EXPBOX_ROM_LAYOUT). The chip-select note of the ROM goes in `firmware.notes`.

## See also

- Firmware, commands, procedures and views: `docs/schema/firmware.md`.
