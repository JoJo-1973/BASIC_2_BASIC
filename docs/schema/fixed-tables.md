---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: Tables that always exist; text moved verbatim from PROJECT.md, not yet consolidated
status: draft
last_review: 2026-12-06
cap: 15 KB
generated_by: docs_split.py
---

# Tables that always exist

<!-- moved verbatim from PROJECT.md (md5 21888ad83e026787ff5d21613940f87a), paragraph ids 40,41,42,43; phase 3 consolidates -->

## 6. Tables that always exist (decision)

These tables exist for every dialect or machine, even when they are not defined for a particular combination. `table_kind` is their catalogue (code, name, **scope**, display order); `table_status` records, for each layer (DIALECT scope) or machine (MACHINE scope), whether the table is `NOT_APPLICABLE` (it does not exist there), `TO_DO`, `PARTIAL` or `COMPLETE`, with notes valid for the whole table.

| Table | Scope | Where |
|---|---|---|
| Glyphs | machine | `charset`, `glyph` |
| Character codes (ASCII, PETSCII, ATASCII…) | dialect | `character_code` |
| Screen codes / video memory | machine | `screen_code` |
| Keyboard codes | dialect | `key_code` |
| Error messages | dialect | `error` |
| Operator precedence | dialect | `syntax_form.precedence` and `associativity`, view `v_operator_precedence` |
| Variables in memory | dialect | `variable_layout_field` |
| Program in memory | dialect | `program_layout_field` |
| Color codes and attributes | machine | `color`, `attribute` |
| Musical notes | dialect | `musical_note` |

- **Character code → screen code → glyph** are three levels. `character_code` (follows the layers) says what each code means for the BASIC: `PRINTABLE` (prints a screen code), `CONTROL` (performs an action), `TOKEN` (prints the keyword with that token), `UNUSED` (no meaning; the screen code it prints, if any). Character codes belong to the dialect because extensions give meanings to control codes (Simons' BASIC, VIC-20 Super Expander); `mode` distinguishes codes that change with the video mode (C128: 40/80 columns). `screen_code` (machine) maps each value in video memory to a glyph number and says whether the hardware inverts it. `glyph` holds one bitmap per glyph number. `v_character` follows the whole chain for each machine and dialect.
- **Keyboard codes** (dialect): the code the BASIC gives for a key, also for keys without a character code (PgUp, NumLock read with INKEY in GW-BASIC or BBC BASIC), and the keyword a key enters (ZX80 K mode). Optional `machine_id`.
- **Musical notes** (dialect): the value written in the sound statement for each note (e.g. ZX Spectrum BEEP: semitones). When the statement wants a frequency (C64), the formula goes in the notes of `table_status`.
- **Operator precedence**: now also with associativity (`LEFT` / `RIGHT`) at equal precedence; the old text feature was removed.
- **Memory**: `variable_layout_field` (fields of each variable type) and `program_layout_field` (fields of a program line), each with position, offset, size, byte order and description. A variable type can be stored in more than one way: `layout` and `layout_name` (ZX80 numeric variable: name of one character / name of more than one character). `memory_area` (follows the layers) says what comes before (`prologue`) and after (`epilogue`) the program and the variables area: `''` = nothing, NULL = not entered.
- **Attributes**: `attribute` (machine), next to `color` (e.g. INK, PAPER, BRIGHT, FLASH on the ZX Spectrum).
- **One-off tables** for special cases (e.g. the C128 escape sequences): a generic grid on a layer or a machine (`custom_table`, `custom_column`, `custom_row`, `custom_cell`).
- A parameter can point to a table **kind** (`table_kind_id`, e.g. COLORS); the actual table depends on the machine being viewed.
- **Tables used by an entry** (decision): found automatically, for entries (not keywords), by the view `v_entry_table_kind` (entry, table kind, rule, detail); the entry page lists them under "Tables", with links to the dialect's panels. Criteria:
  1. transcoding (ASC, CODE, CHR$…) → character codes (actions STR_CHR, STR_CODE);
  2. character redefinition (TI-99 CALL CHAR…) → the table of the encoding the statement uses, usually the screen codes (parameter `table_kind_id`);
  3. keyboard reading → the table of the encoding of the returned value (GET, INKEY$ → character codes; GW-BASIC INKEY$ also keyboard codes, entered by hand in `form_table_kind`);
  4. graphics statements with a color → color codes / attributes (parameter `table_kind_id`);
  5. sound statements with an encoding of the notes → musical notes (parameter `table_kind_id`);
  6. operators → operator precedence (forms with `precedence`);
  7. variable assignment (LET, =, READ, INPUT), also the FOR loop variable, and creation and deletion of variables (DIM, CLEAR) → variables in memory (actions VAR_LET, IO_INPUT, FLOW_FOR, FLOW_NEXT, VAR_DIM, VAR_CLEAR);
  8. jumps to program lines (also RUN n, LIST n, CONTINUE, RETURN) and saving/loading programs, not generic memory blocks → program in memory (actions FLOW_GOTO, FLOW_GOSUB, PROG_RUN, PROG_LIST, FLOW_CONTINUE, FLOW_RETURN, TAPE_SAVE, TAPE_LOAD).
  The action rules are in `action_table_kind` (`data/base.sql`); `form_table_kind` adds the links the rules cannot see.
- **Notes from the features** (decision): the dialect features are shown automatically in the entries they concern, by the view `v_entry_feature_note` (dialect, entry, form, parameter, target, feature, value) built from the rules in `feature_note_rule` (`data/base.sql`). Each rule picks entries by a line-number parameter (`missing_line` set), a parameter nature (e.g. CONDITION), an action or an operator class, and puts the feature in the parameter's allowed values (ALLOWED), next to the form's returned value (RETURN) or in the entry notes (NOTE). Rules:
  - range of line numbers → allowed values of every line-number parameter (ZX80: GO TO, GO SUB, LIST, RUN);
  - LET mandatory/optional → notes of the assignment (action VAR_LET: LET, and `=` as assignment in other dialects);
  - TRUE_VALUE and FALSE_VALUE → returned value of relational, logical and conditional operators; TRUTH_TEST → allowed values of conditions (IF) and notes of logical and conditional operators. Bitwise operators (ZX80 AND, OR, NOT) get all three in their notes, so the reader sees why they work in conditions (comparisons give -1/0, read with the truth test);
  - FOR body executed at least once, loop variable changeable → notes of FOR...TO, NEXT (and FOR...TO...STEP: same actions);
  - fixed tab zone width, variable tab stops → notes of PRINT.
  - lowest array subscript → notes of DIM (action VAR_DIM) and of the assignment (action VAR_LET: LET, and `=` as assignment).
  The texts that repeated these facts by hand were removed (ZX80 LET description, FOR...TO notes). Values not verified show the "to verify" tag; with several dialects, each value is followed by the dialect name.
- **Errors of each entry** (decision): every entry lists the errors it can give, in the view `v_entry_error` (dialect, entry, form, parameter, error, rule, detail, cause, verified). Errors are named by their code and found in each dialect through `v_dialect_error`. Sources:
  1. `entry_error` — written for the entry, with optional form and parameter, a cause (Markdown) and `verified`. With `operation = 'REMOVE'` it takes away an error the other sources would give (ZX80 LIST n: an error while computing n is not reported);
  2. `parameter.error_code` — the error for a value not allowed (ZX80 NEXT: error 1), repeated automatically;
  3. `error_rule` (DIALECT scope: a rule applies in the dialects that contain its layer; no REPLACE/REMOVE) — errors common to many entries, chosen by parameter kind (e.g. NUM_EXPR), action or operator class (e.g. ARITHMETIC). ZX80 rules: numeric expressions, string expressions and conditions → 2 (undefined variable), 3 (subscript), 6 (overflow); array elements → 2 (not dimensioned), 3; arithmetic operators → 6.
  The entry page has an "Errors" section: one line per error and cause, with the parameters and forms it comes from (forms named only if the error does not concern all of them), "automatic" for errors from rules or parameters, "to verify" if not verified; with no cause the error description is shown. ZX80 data (`ERROR_RULES`, `ENTRY_ERRORS` in `data/zx80.py`) were proposed by Claude: all to verify except those the data already stated (PRINT 5, INPUT 8, RETURN 7, STOP 9, NEXT 1, LIST n without errors) and those checked on an emulator (`/` by zero → 6, DIM with a negative size → 3).
