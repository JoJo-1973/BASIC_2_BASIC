---
owner: chat "Organizzazione del database" (consolidated by "Documentazione" 2026-12-06)
scope: tables that exist for every dialect or machine (table_kind, table_status), the chain character code -> screen code -> glyph, memory tables, device codes, and the views that attach tables, feature notes and errors to entries; action collections, SYS_MONITOR, no-errors, OS commands and container entries moved to docs/schema/action-rules-and-special-entries.md on 2026-12-17
status: stable
last_review: 2026-12-27
cap: 15 KB
---

# Tables that always exist

`table_kind` is the catalogue (code, name, **scope**, display order, description); the 13 kinds are the rows of `data/base.sql` (GLYPHS, CHARACTER_CODES, SCREEN_CODES, KEYBOARD_CODES, ERRORS, OPERATOR_PRECEDENCE, VARIABLE_LAYOUT, PROGRAM_LAYOUT, COLORS, MUSICAL_NOTES, FIRMWARE_COMMANDS, CONTROL_STRUCTURES, DEVICE_CODES): read them there. Scope MACHINE or DIALECT. `table_status` records, for each layer (DIALECT scope) or machine (MACHINE scope), whether the table is `NOT_APPLICABLE` (it does not exist there), `TO_DO`, `PARTIAL` or `COMPLETE`, with notes valid for the whole table. A dialect or machine without a `table_status` row for a kind is a gap in the Diagnostics.

## What each table holds

- **Character code -> screen code -> glyph** are three levels. `character_code` (dialect, follows the layers) says what each code means for the BASIC: `PRINTABLE` (prints a screen code), `CONTROL` (performs an action), `TOKEN` (prints the keyword with that token), `UNUSED` (no meaning; the screen code it prints, if any). It belongs to the dialect because extensions give meanings to control codes (Simons' BASIC, VIC-20 Super Expander); `mode` distinguishes codes that change with the video mode (C128: 40/80 columns). `screen_code` (machine) maps each value in video memory to a glyph number and says whether the hardware inverts it. `glyph` holds one bitmap per glyph number. `v_character` follows the whole chain for each machine and dialect. Control codes and names: `control-codes.md`; character sets and glyphs: `character-sets-and-glyphs.md`; Unicode: `unicode.md`.
- **Keyboard codes** (dialect, optional `machine_id`): the code the BASIC gives for a key, also for keys without a character code (PgUp, NumLock read with INKEY in GW-BASIC or BBC BASIC), and the keyword a key enters (ZX80 K mode). Details: `keyboard-codes.md`.
- **Musical notes** (dialect): the value written in the sound statement for each note (e.g. ZX Spectrum BEEP: semitones). When the statement wants a frequency (C64), the formula goes in `musical_note_rule` (`machine-page.md`).
- **Operator precedence**: `syntax_form.precedence` and `associativity` (`LEFT` / `RIGHT`) at equal precedence, view `v_operator_precedence`.
- **Memory**: `variable_layout_field` (fields of each variable type) and `program_layout_field` (fields of a program line), each with position, offset, size, byte order and description. A variable type can be stored in more than one way: `layout` and `layout_name` (ZX80 numeric variable: name of one character / of more than one). `memory_area` (follows the layers) says what comes before (`prologue`) and after (`epilogue`) the program and the variables area: `''` = nothing, NULL = not entered. On machines with word sizes that are not bytes (GE-235, 20-bit words) the layouts are described in the notes: `variable_layout_field` counts bytes.
- **Colours and attributes** (machine): `color`, `attribute` (e.g. INK, PAPER, BRIGHT, FLASH on the ZX Spectrum); see `colour-and-palettes.md`, `machine-page.md`.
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

- **Evidence** (user decision 2026-12-27): `entry_error` and `error_rule` carry `evidence` (MANUAL / TESTED / INFERRED, never NULL once the owner has filled it; see the paragraph "Evidence" of `docs/rules/project-rules.md`) besides `verified`: it says where the fact "this condition raises this error" comes from (the manual, the ROM listing, a test). `verified` stays 0 until the user sets it.

## Device codes (kind DEVICE_CODES, 2026-12-14)

Dialect scope, follows the layers (`operation` ADD / REPLACE / REMOVE). Table `device_code` (layer, `device` in plain words, `code` as the dialect writes it, Markdown `description`, source, page, evidence): the names or numbers with which the statements address the printer, the tape, the disks, the joystick, the screen (`#1`, `LPT:`, `CAS:`, drive 1). Each dialect chat enters its own rows; until a dialect has rows the site shows no link. The parameter that takes a device is a parameter kind (device number, device name); the code values are not repeated in the statements.

A table kind with `is_optional = 1` (COLORS, MUSICAL_NOTES, DEVICE_CODES; user decision 2026-12-17) is not a gap when a dialect or machine has no rows: the generic check of the tables skips it and the site shows it only when it exists.

## Sources: `page` and `location` (user decision 2026-12-27)

- `page` is the page of the source where the fact is stated: a number, or a non-numeric form (`iv`, `A-3`, `22b`); never with a prefix (`p.`, `pp.`), never a list or a range with `;`, no `$`, no `(`, at most 20 characters.
- `location` (next to `page` in `fact_source` and in the lineage source tables) says where on the page or when there is no page: parts separated by `;`, each starting with a canonical abbreviation: `ch.` chapter, `sec.` section, `App.` appendix, `Tab.` table, `Fig.` figure, `Pt.` part, `Sh.` sheet, `Col.` column, `Fn.` footnote, `Ex.` example, `Ln.` line, or `@` an address of the listing. Example: page `52`, location `sec. 3; Tab. 2`.
- The view `v_page_location_problem` lists the rows that break these rules (must end empty once the owners have converted their rows). `python tools/page_split.py "p. 52; sec. 3"` splits an old text into `page` and `location`; `--db basic2basic.db` lists the old values and those to convert by hand.

## The source of a row

See `schema/fact-source.md` (table `fact_source`, composite keys, transition) and `schema/source-references.md` (the `[N] locator` form in texts).
