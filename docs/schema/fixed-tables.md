---
owner: chat "Organizzazione del database" (consolidated by "Documentazione" 2026-12-06)
scope: tables that exist for every dialect or machine (table_kind, table_status), the chain character code -> screen code -> glyph, memory tables, and the views that attach tables, feature notes and errors to entries
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Tables that always exist

`table_kind` is the catalogue (code, name, **scope**, display order, description); the 12 kinds are the rows of `data/base.sql` (GLYPHS, CHARACTER_CODES, SCREEN_CODES, KEYBOARD_CODES, ERRORS, OPERATOR_PRECEDENCE, VARIABLE_LAYOUT, PROGRAM_LAYOUT, COLORS, MUSICAL_NOTES, FIRMWARE_COMMANDS, CONTROL_STRUCTURES): read them there. Scope MACHINE or DIALECT. `table_status` records, for each layer (DIALECT scope) or machine (MACHINE scope), whether the table is `NOT_APPLICABLE` (it does not exist there), `TO_DO`, `PARTIAL` or `COMPLETE`, with notes valid for the whole table. A dialect or machine without a `table_status` row for a kind is a gap in the Diagnostics.

## What each table holds

- **Character code -> screen code -> glyph** are three levels. `character_code` (dialect, follows the layers) says what each code means for the BASIC: `PRINTABLE` (prints a screen code), `CONTROL` (performs an action), `TOKEN` (prints the keyword with that token), `UNUSED` (no meaning; the screen code it prints, if any). It belongs to the dialect because extensions give meanings to control codes (Simons' BASIC, VIC-20 Super Expander); `mode` distinguishes codes that change with the video mode (C128: 40/80 columns). `screen_code` (machine) maps each value in video memory to a glyph number and says whether the hardware inverts it. `glyph` holds one bitmap per glyph number. `v_character` follows the whole chain for each machine and dialect. Control codes and names: `control-codes.md`; character sets and glyphs: `character-sets-and-glyphs.md`; Unicode: `unicode.md`.
- **Keyboard codes** (dialect, optional `machine_id`): the code the BASIC gives for a key, also for keys without a character code (PgUp, NumLock read with INKEY in GW-BASIC or BBC BASIC), and the keyword a key enters (ZX80 K mode). Details: `keyboard-codes.md`.
- **Musical notes** (dialect): the value written in the sound statement for each note (e.g. ZX Spectrum BEEP: semitones). When the statement wants a frequency (C64), the formula goes in `musical_note_rule` (`machine-page.md`).
- **Operator precedence**: `syntax_form.precedence` and `associativity` (`LEFT` / `RIGHT`) at equal precedence, view `v_operator_precedence`.
- **Memory**: `variable_layout_field` (fields of each variable type) and `program_layout_field` (fields of a program line), each with position, offset, size, byte order and description. A variable type can be stored in more than one way: `layout` and `layout_name` (ZX80 numeric variable: name of one character / of more than one). `memory_area` (follows the layers) says what comes before (`prologue`) and after (`epilogue`) the program and the variables area: `''` = nothing, NULL = not entered. On machines with word sizes that are not bytes (GE-235, 20-bit words) the layouts are described in the notes: `variable_layout_field` counts bytes.
- **Colours and attributes** (machine): `color`, `attribute` (e.g. INK, PAPER, BRIGHT, FLASH on the ZX Spectrum); see `colour-and-palettes.md`, `machine-page.md`.
- **One-off tables** for special cases (e.g. the C128 escape sequences): a generic grid on a layer or a machine (`custom_table`, `custom_column`, `custom_row`, `custom_cell`).
- A parameter can point to a table **kind** (`table_kind_id`, e.g. COLORS); the actual table depends on the machine being viewed.

## Tables used by an entry (view `v_entry_table_kind`: entry, table kind, rule, detail)

Found automatically for entries (not keywords); the entry page lists them under "Tables", linked to the dialect's panels. Criteria:

1. transcoding (ASC, CODE, CHR$...) -> character codes (actions STR_CHR, STR_CODE);
2. character redefinition (TI-99 CALL CHAR...) -> the table of the encoding the statement uses, usually screen codes (parameter `table_kind_id`);
3. keyboard reading -> the table of the encoding of the returned value (GET, INKEY$ -> character codes; GW-BASIC INKEY$ also keyboard codes, entered by hand in `form_table_kind`);
4. graphics statements with a colour -> colour codes / attributes (parameter `table_kind_id`);
5. sound statements with an encoding of the notes -> musical notes (parameter `table_kind_id`);
6. operators -> operator precedence (forms with `precedence`);
7. variable assignment (LET, =, READ, INPUT), the FOR loop variable, creation and deletion of variables (DIM, CLEAR) -> variables in memory (actions VAR_LET, IO_INPUT, FLOW_FOR, FLOW_NEXT, VAR_DIM, VAR_CLEAR);
8. jumps to program lines (also RUN n, LIST n, CONTINUE, RETURN) and saving/loading programs, not generic memory blocks -> program in memory (actions FLOW_GOTO, FLOW_GOSUB, PROG_RUN, PROG_LIST, FLOW_CONTINUE, FLOW_RETURN, TAPE_PROG_SAVE, TAPE_PROG_LOAD, DISK_PROG_SAVE, DISK_PROG_LOAD, LINK_PROG_SAVE, LINK_PROG_LOAD).

The action rules are in `action_table_kind` (`data/base.sql`, 25 rows); `form_table_kind` adds the links the rules cannot see (empty today). FOR, GOSUB and DEF FN entries show CONTROL_STRUCTURES by the same rule (`control-structures.md`).

## Notes from the features (view `v_entry_feature_note`: dialect, entry, form, parameter, target, feature, value)

The dialect features are shown automatically in the entries they concern, built from the rules in `feature_note_rule` (`data/base.sql`, 32 rows). Each rule picks entries by a line-number parameter (`missing_line` set), a parameter nature (e.g. CONDITION), an action or an operator class, and puts the feature in the parameter's allowed values (ALLOWED), next to the form's returned value (RETURN) or in the entry notes (NOTE). Rules: range of line numbers -> allowed values of every line-number parameter; LET mandatory/optional -> notes of the assignment (VAR_LET); TRUE_VALUE and FALSE_VALUE -> returned value of relational, logical and conditional operators; TRUTH_TEST -> allowed values of conditions (IF) and notes of logical and conditional operators (bitwise operators get all three, so the reader sees why they work in conditions: comparisons give -1/0, read with the truth test); FOR body executed at least once and loop variable changeable -> notes of FOR...TO, NEXT, FOR...TO...STEP; fixed tab zone width and variable tab stops -> notes of PRINT; lowest array subscript -> notes of DIM and of the assignment. Texts that repeat these facts by hand are not written in entries. Values not verified show the "to verify" tag; with several dialects each value is followed by the dialect name. The catalogue of features is in `base.sql`.

## Errors of each entry (view `v_entry_error`: dialect, entry, form, parameter, error, rule, detail, cause, verified)

Errors are named by code and found in each dialect through `v_dialect_error`. Sources:

1. `entry_error`: written for the entry, with optional form and parameter, a cause (Markdown) and `verified`. With `operation = 'REMOVE'` it takes away an error the other sources would give (ZX80 LIST n: an error while computing n is not reported);
2. `parameter.error_code`: the error for a value not allowed (ZX80 NEXT: error 1), repeated automatically;
3. `error_rule` (DIALECT scope: a rule applies in the dialects that contain its layer; no REPLACE/REMOVE): errors common to many entries, chosen by parameter kind (e.g. NUM_EXPR), action or operator class (e.g. ARITHMETIC). ZX80 rules: numeric expressions, string expressions and conditions -> 2 (undefined variable), 3 (subscript), 6 (overflow); array elements -> 2 (not dimensioned), 3; arithmetic operators -> 6.

The entry page has an "Errors" section: one line per error and cause, with the parameters and forms it comes from (forms named only if the error does not concern all of them), "automatic" for errors from rules or parameters, "to verify" if not verified; with no cause the error description is shown. ZX80 data are in `ERROR_RULES` and `ENTRY_ERRORS` of `data/zx80.py` (see `docs/systems/zx80.md` for what is verified).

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
