---
owner: chat "Organizzazione del database" (consolidated by "Documentazione" 2026-12-06)
scope: firmware, firmware commands, procedures, action coverage views, firmware syntax trees, firmware access modes, and how the site shows them; the column list is in schema.sql
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Firmware, procedures and firmware access

Columns, CHECKs and triggers are in `schema.sql`; this file gives the rules and the meaning. Dartmouth firmware data: `docs/systems/dartmouth-firmware.md`.

## Firmware and commands

- `firmware`: of a machine, of a hardware module (a drive DOS, the ROM of a card) or of a module on a machine; at least one owner (CHECK). `kind` is MONITOR, LOADER, OPERATING_SYSTEM, CARD_ROM or OTHER. `rom_range` is text: one range (`$FF00-$FFFF`) or several blocks separated by commas, each with its content in brackets (`$C000-$CFFF (Monitor), $D000-$D3FF (Print driver)`); the site builds the table ROM range | Content of the Description from it (`docs/STYLE_SITE.md` M4; a block without content shows the firmware name, no range shows "not recorded"). `parse_mode` is IMMEDIATE (each command runs as soon as it is recognized), WHOLE_LINE or NULL; `error_effect` (Markdown) says what happens on any error or character not accepted; `prompt`, `input_buffer_size`, `overflow_effect`. `state_description` (Markdown, one paragraph): what the state kept between commands is for; the site shows it above the state table, and a firmware with state needs it (`docs/STYLE_SITE.md` M6, check M12 of `tests/site_rules.py`). Written by the chat that owns the firmware data.
- `firmware_command`: name, plain-text `syntax`, Markdown description, `evidence`, source and page. Its actions are in `firmware_command_action` (command, action, `coverage` FULL/PARTIAL, notes): one command can do several actions. The monitor commands are **not** dialect entries (no layers, no syntax tree of a dialect).
- Table kind `FIRMWARE_COMMANDS` (scope MACHINE, id 11) is in `data/base.sql`. It is not hidden: without a `table_status` it is a gap in the Diagnostics. A dialect on a machine without a monitor adds its NOT_APPLICABLE row (ZX80, FX-700P, PB-100, PC-4 do); GE machines PARTIAL (`MACHINE_FW_STATUS` of `dartmouth.py`); Apple-1 PARTIAL, Replica 1 TO_DO.

## Procedures

- `procedure` (code, name, owned by a dialect, a machine, or both; at least one) and `procedure_step`. `detail` is `STEPS` (**at most 4** steps, enforced by the trigger `tr_procedure_step_limit`) or `MENTION_ONLY` (too long: name and description only). A step is `BASIC` (optionally linked to an `entry`), `FIRMWARE` (optionally linked to a `firmware_command`), `KEYS` or `TEXT`. `verified` as for examples: **what Claude writes starts at 0**.
- `procedure_action` (procedure, action, `coverage`, notes) is to procedures what `form_action` is to forms.
- Open: whether `procedure` needs its own `evidence` (today only `verified`, to avoid two flags for the same thing).

## Views

- `v_dialect_procedure` (dialect, procedure, `machine_id`): the procedures of a dialect, its own plus those of the machines that host it. `machine_id` NULL = every machine of the dialect; set = that machine only (a procedure with both `dialect_id` and `machine_id` counts only there).
- `v_action_cover` (dialect, `machine_id`, action, `kind` ENTRY / PROCEDURE / FIRMWARE, with the entry and form, the procedure or the firmware command, coverage, `notes`, `verified` for procedures, `evidence` for firmware commands): `machine_id` NULL = every machine of the dialect (always for entries); a firmware command counts on the machine of its firmware, or, when the firmware belongs only to a hardware module (`machine_id` NULL), on every machine that has the module (`machine_hardware_module`), for every dialect that machine hosts.
- `v_equivalence_procedure` (pairs of dialects with the same action where at least one side is a procedure or a firmware command, with `from_kind`, `to_kind`, `from_machine_id`, `to_machine_id`) and `v_uncovered_action_all` (as `v_uncovered_action`, but an action done by a procedure or a firmware command is covered; covered on any machine of the target dialect counts). `v_equivalence` and `v_uncovered_action` stay unchanged (entries only).
- PARTIAL counts as covered for every kind; the partial coverage stays visible next to the equivalent.
- `build_site.py` does not use `v_equivalence`/`v_uncovered_action`: it computes equivalents and uncovered actions in Python from `form_action`, and reads `v_action_cover` (without the view it falls back to `form_action`). The `_procedure`/`_all` views are for queries in Letos.

## Syntax trees of firmware commands

- `syntax_node` and `parameter` take `firmware_command_id` (exactly one owner among form, construct, firmware command: CHECK; root index `ux_root_firmware_command`), so the command trees reuse SEQUENCE, CHOICE, OPTIONAL, REPEAT, LIST, LITERAL, PARAMETER. Node kind `COMMAND` (`command_ref_id`, a command of the same firmware) lets a whole line be a REPEAT of commands; trigger `tr_node_command` requires the command to belong to the same firmware as the tree. `firmware_command.syntax` stays as the original text.
- `parameter_kind` is owned by a layer **or** by a firmware (`firmware_id`, exactly one: the kinds of a monitor do not appear among the BASIC parameter types) and has `radix` (2, 8, 10, 16) and `digits_kept` (only the last N digits typed count, no error: Apple-1 address 4, byte 2). A number typed without a mark is read in `radix`; a base mark (`$`, `%`, `0x`, `&H`, suffix `H`) is a row of `parameter_kind_base_mark` (mark, PREFIX/SUFFIX, radix, case_sensitive): optional when the kind also has a `radix`, required when `radix` is NULL. Two firmware that use the same type (Apple-1 WozMon and ACI) have two identical `parameter_kind` rows.
- State between commands: `firmware_state` (code, name, description, `lifetime` PERSISTENT/LINE/NULL, `initial_value`) and `firmware_command_state` (command, state, access READS/WRITES/READS_WRITES, effect, `evidence`, `source_id`: what is read in a listing and what the user states differ).
- `firmware_ignored_code` (firmware, first and last 7-bit code, notes): codes the firmware ignores wherever they come (Apple-1 monitor: every code below `.`, $20-$2D; ACI: only the space). The tree then has no separator. A list separator "space or comma" is a CHOICE of two LITERAL nodes after the item. The greediness of a command (e.g. the write command takes every number up to the end of the line or up to `.`, `:`, `R`) is in the `notes` of the REPEAT node; the mode that changes the meaning of a number is a firmware state. What is not in the tree is an error, described by `error_effect`.
- `firmware_input_key` (firmware, real code with bit 7, effect; the name comes from `code & $7F`).
- Apple I is the first dialect to use them (`docs/systems/apple1.md`).

## Firmware access modes (`firmware_access`, `v_firmware_alias`)

- For the COMX-35 cards: CARD calls <-> CALL addresses, the CALL (@C040,n) selector codes and the aliases between them. One `firmware_command` per routine; one `firmware_access` row per way to call it: `via` CARD (`CARD Pm`, parameter = m), CALL (`CALL (@C070)`, no parameter) or CALL_SELECT (`CALL (@C040,2)`, parameter = n); `syntax` as typed (`UNIQUE (firmware_id, syntax)`); `parameter` and `parameter_last` for a range of codes that behave the same; `outcome`: RUNS (the routine of `firmware_command_id`, mandatory; command and access have the same firmware: composite foreign key), ERROR (error or message in `message`; may name the command that raises it), NOT_ASSIGNED (valid code, no routine: a DUMMY entry; no command), UNDEFINED (behaviour not known; no command); `message` only when the outcome is not RUNS; CARD and CALL_SELECT need `parameter`; `evidence`, `source_id`, `page`. View `v_firmware_alias`: commands with more than one RUNS access (accesses, number of different `via`, syntaxes). It replaces the custom tables COMX35_PRINTER_CALLS and COMX35_PRINTER_PROGRAMS. A command reached only by a token of its own (the USB statements of the Superboard) has no access rows. The data come from the COMX chat.
- Order of the Commands table for a firmware with access modes (user decision, 2026-12-05): first the commands reachable with CARD, by CARD parameter; then those reachable with CALL (@C040,n) without a CARD equivalent, by n; then those reachable only with CALL (@xxxx), by address; then commands with no access. Each command appears once, in the first group it qualifies for; its Syntax cell lists all its RUNS accesses (CARD, then CALL (@C040,n), then CALL (@xxxx)). Firmware without `firmware_access` keeps its order.
- Calls that run no command (ERROR, NOT_ASSIGNED, UNDEFINED) are the table "Calls that run no command" in General syntax, only when there are some. A module with several firmware (printer card: parallel, serial, F&M) has one section per firmware (title = `<module name> - <firmware name>`; the first carries description and layer).

## How the site shows them

- Actions table: the entries stay listed as links; a procedure adds a **P** mark, a firmware command an **F** mark (a cell with only marks is not hatched); name and machine in the tooltip, `~` after the letter = partial.
- Entry page and translator: procedure = name, numbered steps (at most 4) or only its description if `MENTION_ONLY`, "to verify" if `verified` = 0, link to the "Procedures" panel (`#procedures`) of the dialect page; firmware command = name, syntax as code, firmware, machine, evidence mark, link to the "Firmware commands" table (`#firmware`) of the machine page. The search index has "Procedure" and "Firmware command" items. The Diagnostics (Gaps) list procedures with `verified` = 0 and firmware commands without `evidence`.
- Machine page: one section per firmware with the fixed sub-sections Description, UI, General syntax, Commands (empty = "None"): `docs/site/machine-page.md`. The earlier design with a "Grammar of the line" section, Value types, State matrix and rebuilt-syntax boxes was replaced on 2026-12-05 (the templates no longer contain it). Diagnostics: firmware commands without tree, value types without notes, states without lifetime, firmware without `parse_mode`.
- Needs `python build_site.py`; the database must contain the data (`rebuild_all.py`).
