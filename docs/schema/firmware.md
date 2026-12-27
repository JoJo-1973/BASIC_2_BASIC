---
owner: chat "Organizzazione del database" (consolidated by "Documentazione" 2026-12-06)
scope: firmware, firmware commands, procedures, action coverage views,  the column list is in schema.sql
status: stable
last_review: 2026-12-27
cap: 15 KB
---

# Firmware, procedures and firmware access

Columns, CHECKs and triggers are in `schema.sql`; this file gives the rules and the meaning. Dartmouth firmware data: `docs/systems/dartmouth-firmware.md`.

## Firmware and commands

- `firmware`: of a machine, of a hardware module (a drive DOS, the ROM of a card) or of a module on a machine; at least one owner (CHECK). `kind` is MONITOR, LOADER, OPERATING_SYSTEM, CARD_ROM or OTHER. `rom_range` is text: one range (`$FF00-$FFFF`) or several blocks separated by commas, each with its content in brackets (`$C000-$CFFF (Monitor), $D000-$D3FF (Print driver)`); the site builds the table ROM range | Content of the Description from it (`docs/STYLE_SITE.md` M4; a block without content shows the firmware name, no range shows "not recorded"). `parse_mode` is IMMEDIATE (each command runs as soon as it is recognized), WHOLE_LINE or NULL; `error_effect` (Markdown) says what happens on any error or character not accepted; `prompt`, `input_buffer_size`, `overflow_effect`. `state_description` (Markdown, one paragraph): what the state kept between commands is for; the site shows it above the state table, and a firmware with state needs it (`docs/STYLE_SITE.md` M6, check M12 of `tests/site_rules.py`). Written by the chat that owns the firmware data.
- `firmware_command`: name, plain-text `syntax`, Markdown description, `evidence`, source and page; optional `entry_id` (the BASIC entry the command implements: COMX-35 `DOS xxx` and `USB xxx`; several commands can point to the same entry; NULL for monitor commands), which the site uses to link the command to the entry. Its actions are in `firmware_command_action` (command, action, `coverage` FULL/PARTIAL, notes): one command can do several actions. The monitor commands are **not** dialect entries (no layers, no syntax tree of a dialect).
- Table kind `FIRMWARE_COMMANDS` (scope MACHINE, id 11) is in `data/base.sql`. It is not hidden: without a `table_status` it is a gap in the Diagnostics. A dialect on a machine without a monitor adds its NOT_APPLICABLE row (ZX80, FX-700P, PB-100, PC-4 do); GE machines PARTIAL (`MACHINE_FW_STATUS` of `dartmouth.py`); Apple-1 PARTIAL, Replica 1 TO_DO.

## Procedures

- `procedure` (code, name, owned by a dialect, a machine, or both; at least one) and `procedure_step`. `detail` is `STEPS` (**at most 4** steps, enforced by the trigger `tr_procedure_step_limit`) or `MENTION_ONLY` (too long: name and description only). A step is `BASIC` (optionally linked to an `entry`), `FIRMWARE` (optionally linked to a `firmware_command`), `KEYS` or `TEXT`. `verified` as for examples: **what Claude writes starts at 0**.
- `procedure_action` (procedure, action, `coverage`, notes) is to procedures what `form_action` is to forms.
- Open (user to decide): whether `procedure` needs its own `evidence` (today only `verified`, to avoid two flags for the same thing). `procedure_step` and `procedure_action` have `evidence` since 2026-12-27: for a step it says how its `expected_result` is known.

- **Evidence** (user decision 2026-12-27): `evidence` (MANUAL / TESTED / INFERRED, never NULL once the owner has filled it; see the paragraph "Evidence" of `docs/rules/project-rules.md`) is on `firmware`, `firmware_state`, `firmware_input_key`, `firmware_ignored_code`, `firmware_error_command`, `firmware_command_action`, `procedure_step` and `procedure_action`, besides the tables that had it. TESTED only when the test covered that very row (Rule T for the entries).

## Views

- `v_dialect_procedure` (dialect, procedure, `machine_id`): the procedures of a dialect, its own plus those of the machines that host it. `machine_id` NULL = every machine of the dialect; set = that machine only (a procedure with both `dialect_id` and `machine_id` counts only there).
- `v_action_cover` (dialect, `machine_id`, action, `kind` ENTRY / PROCEDURE / FIRMWARE, with the entry and form, the procedure or the firmware command, coverage, `notes`, `verified` for procedures, `evidence` for firmware commands): `machine_id` NULL = every machine of the dialect (always for entries); a firmware command counts on the machine of its firmware, or, when the firmware belongs only to a hardware module (`machine_id` NULL), on every machine that has the module (`machine_hardware_module`), for every dialect that machine hosts.
- `v_equivalence_procedure` (pairs of dialects with the same action where at least one side is a procedure or a firmware command, with `from_kind`, `to_kind`, `from_machine_id`, `to_machine_id`) and `v_uncovered_action_all` (as `v_uncovered_action`, but an action done by a procedure or a firmware command is covered; covered on any machine of the target dialect counts). `v_equivalence` and `v_uncovered_action` stay unchanged (entries only).
- PARTIAL counts as covered for every kind; the partial coverage stays visible next to the equivalent.
- `build_site.py` does not use `v_equivalence`/`v_uncovered_action`: it computes equivalents and uncovered actions in Python from `form_action`, and reads `v_action_cover` (without the view it falls back to `form_action`). The `_procedure`/`_all` views are for queries in Letos.

## See also

- Syntax trees, access modes and the site view: `docs/schema/firmware-trees-access.md`.
