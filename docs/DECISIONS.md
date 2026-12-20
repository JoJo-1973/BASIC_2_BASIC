---
owner: chat "Documentazione"
scope: newest decisions (one line each) and the index of the decision files by topic; the older decisions are in docs/decisions/
status: stable
last_review: 2026-12-12
cap: 40 KB (append-only log)
---

# Decision log

Format, one line each, newest at the bottom:

`D-NNNN | YYYY-MM-DD | chat | summary (<= 200 characters) | link or "-"`

Codes are never reused. A superseded decision moves to `docs/archive/DECISIONS_superseded_*.md` with the decision that replaces it. **Newer decisions win**: the ones below are newer than every decision in `docs/decisions/`.

New decisions are appended here. When this file passes 12 KB, Documentazione moves the oldest ones to the topic file they belong to (nothing is dropped).

## Decisions by topic: read the file of your topic besides this one

| File | Topic | Decisions |
|---|---|---|
| `docs/decisions/process.md` | Process: documentation, files, repository, ids and chats | 46 |
| `docs/decisions/schema.md` | Schema and database: tables, vocabularies, glyphs and Unicode | 19 |
| `docs/decisions/schema-entries-and-types.md` | Schema: actions, entries, firmware, types (newer decisions) | 38 |
| `docs/decisions/site.md` | Site: design, machine page, style rules | 36 |
| `docs/decisions/site-entry-page.md` | Site: entry page (rules A7 to A22 and later) | 40 |
| `docs/decisions/systems.md` | Systems: decisions and facts of each machine and dialect | 49 |
| `docs/decisions/taxonomy.md` | Taxonomy and lineage | 7 |
| `docs/decisions/tests.md` | Tests and verification | 17 |

## Newest decisions

D-0274 | 2026-12-19 | user | Parameter types panel approved: groups by nature, columns Parameter type, Accepts, Limits, Notes; condition shown as Boolean / Integer / any numeric type; FX-700P exclusive string is its own data type (30 characters), role GENERAL; new role USER_FUNCTION | docs/_inbox/organizzazione/2026-12-19-1530_interfaccia_parameter-types-panel.md
D-0275 | 2026-12-19 | user | the entries (forms, parameters, return types) of all dialects refer to the Data types, Variable types and Parameter types of their dialect; owners to be told by Organizzazione | docs/_inbox/organizzazione/2026-12-19-1535_interfaccia_entries-follow-the-types.md
D-0276 | 2026-12-19 | user | a manual is cited as a numbered source with the section ("[1] sec. 5.2"), never in free text; test check_reference_placement extended | docs/site/style-entry-page.md
D-0277 | 2026-12-18 | Test | rule (user): all numeric representations in non decimal bases are tested if the dialect supports them; gen_from_db.py writes items base:<mark>:digits/range/invalid/use for every parameter_kind_base_mark row | tests/PROCEDURE.md
D-0278 | 2026-12-18 | Test | COMX-35 V1.04 test cases carry dialect COMX35_BASIC_V104 and count only for V1.04; the other cases count only for the V1.00 dialects | tests/PROCEDURE.md
D-0279 | 2026-12-19 | Test | mandatory test checks for every dialect that has the feature: numeric representations in non decimal bases (D-0277) and strings as arrays of characters (string as array, array of strings with one more dimension, DIM fixing the length) | docs/rules/test-suites.md
D-0280 | 2026-12-19 | Organizzazione | entries (forms, parameters, return types, syntax) refer to the three type tables of the dialect (Data, Variable, Parameter types); a manual is cited as a numbered source with section (text. [1] sec. 5.2), never as free text (user 15:26-15:31) | docs/schema/parameter-types-and-returns.md
D-0281 | 2026-12-19 | user | COMX-35 IF uses a single CONDITION node (type class BOOLEAN, condition_value BOOLEAN); the two comparison forms are removed (reported by COMX-35 via Organizzazione) | docs/systems/comx35.md
D-0282 | 2026-12-19 | Test | new machine: Test searches a reference emulator meeting five requirements (headless automated runs, usable output, key and input injection, peripheral emulation, accuracy) | tests/PROCEDURE.md
D-0283 | 2026-12-19 | Test | characteristics 32-36 (STRINGS_AS_ARRAYS, DIM_REQUIREMENT, MAX_ARRAY_DIMENSIONS, SHARED_NAME_SPACE, FORMAL_PARAMETER_SCOPE) are test items for every dialect, key feature:<CODE> (task 5) | tests/PROCEDURE.md
D-0284 | 2026-12-19 | user | two mandatory editing tables for every dialect: entry of a line and modification of an existing line; four editor classes (none / recall command or key / EDIT environment with commands / full-screen editor); AUTO is an entry aid, not editing; schema follows the mockup | docs/schema/
D-0285 | 2026-12-19 | user | editing tables: one panel "Editing" in the group Language; tables separate per configuration; USB LINE and USB SCREEN link to the table of their configuration; closed list of operations with standard names; WozMon and ACI keys stay in the firmware section, only BASIC editing moves | docs/_inbox/organizzazione/2026-12-19-1840_interfaccia_editing-tables-mockup.md
D-0286 | 2026-12-19 | user | panel Procedures of the dialect page (A32): index, steps in a table with Step/Where/Result, firmware of each step in Where; C100R starts the ACI and the final backslash marks the return to the WozMon (annotations to the Apple I owner); procedures that only describe editing leave the panel when the Editing tables have their rows | docs/site/style-dialect-page.md
D-0287 | 2026-12-19 | Organizzazione | editing tables schema: closed list of 16 operations, configurations with class NONE/RECALL/EDIT_ENVIRONMENT/FULL_SCREEN, switch table, rows linking key_code, entry or firmware command; AUTO only in the entry table | docs/schema/editing.md
D-0288 | 2026-12-19 | user | panel Editing of the dialect page (A31): link after Errors in the group Language, index of the configurations, tables Line entry and Line editing for each configuration (Operation, Key or command, Notes, Evidence); the firmware command is shown with its firmware; test check_editing_panel | docs/site/style-dialect-page.md
D-0289 | 2026-12-19 | user | panel Layers of the dialect page (A33): a table from the topmost layer to the core with presence, author, year, number of entries added/replaced/removed and the note; the note of a layer is short (one sentence, 120 characters at most) and a longer one is not shown but reported by the test as a data gap | docs/site/style-dialect-page.md
D-0290 | 2026-12-19 | user | panel Features of the dialect page (A34): line with the counts, row of column names, count of entered characteristics on each section, value in plain text (code font only for one character or a code with a prefix), notes follow A26 and G15; A26 also catches "Manual 5.3:" and "section 4.2 of the technical manual" in free text | docs/site/style-dialect-page.md
D-0291 | 2026-12-19 | user | operator classes in the order Grouping, Unary arithmetic, Arithmetic, String, Logical, Relational, Indirection (was memory); the panel has one row for each class and each associativity inside a level; the parentheses and the unary plus are always listed; the class belongs to the form of the entry | docs/_inbox/organizzazione/2026-12-19-2340_interfaccia_operator-classes.md
D-0292 | 2026-12-19 | user | in the operator precedence panel the class of a row comes from the action of the form (addition and concatenation are two actions, OP_ADD and STR_CONCAT, even if they are written with the same character); the calls of functions (intrinsic and user-defined) are two rows of the table, in the first class | docs/_inbox/organizzazione/2026-12-19-2355_interfaccia_operator-classes-from-actions.md
D-0293 | 2026-12-19 | user | panel Operator precedence (A35): columns Precedence, Class, Operators, Associativity; a row for each precedence, class and associativity; classes in the order Function call, Grouping, Unary arithmetic, Arithmetic, String, Logical, Bitwise, Conditional, Relational, Indirection; parentheses, unary plus and the two calls of functions always listed; the class is the operator_class of the form (unary arithmetic derived from OP_NEG/OP_POS); indirection replaces memory | docs/site/style-dialect-page.md
D-0294 | 2026-12-19 | user | operator classes Logical, Bitwise and Conditional stay separate in the panel Operator precedence (A35) | docs/site/style-dialect-page.md
D-0295 | 2026-12-19 | user | the table Constructs is OPTIONAL: link in the group Optional of the table bar (only when the dialect has a construct), panel as a table (Construct, Syntax, Notes, Used by); rules A29 and A36 | docs/site/style-dialect-page.md

D-0296 | 2026-12-20 | user | panel Error messages (A37): short messages as stored by the owners, no Code column, numbered errors first then alphabetical, column Raised by, Meaning, counts line, errors that cannot be trapped in a second table (error.trappable); table notes carry the printed form and encoded values | docs/site/style-dialect-page.md
D-0297 | 2026-12-19 | Organizzazione | editor default is counted per dialect stack (v_editor_config_gap counts layer inheritance); COMX-35 F&M V2.00 screen editor REPLACEs the line editor; Superboard power-up editor not entered until Test answers | docs/schema/editing.md
D-0298 | 2026-12-20 | Organizzazione | operator classes in panel order (MEMORY renamed INDIRECTION, UNARY_ARITHMETIC and FUNCTION_CALL added), associativity NONE, new actions 356-361 (OP_INTDIV, OP_IMP, OP_EQV, INDIRECT_*), table function_call_precedence | docs/schema/operators-keywords-notation.md

D-0299 | 2026-12-20 | user | panel Keywords (A38): Abbreviation and Typed as are separate columns; Typed as only presents the keyboard codes; key sequences in the abbreviations are a data gap (owners extract them from the ROM, or the manual); counts line, Notes column, grey "no token", columns only when used, equal values once (A13) | docs/site/style-dialect-page.md
D-0300 | 2026-12-20 | user | existence and behaviour of the unary plus (accepted or not, with strings, precedence) is a mandatory coverage check for every dialect (key mandatory:UNARY_PLUS), because manuals often omit it | docs/rules/test-suites.md
D-0301 | 2026-12-20 | docs | docs/INDEX.md is split: docs/INDEX_sources.md (data/sources) and docs/INDEX_archive.md (docs/archive) are generated by tools/docs_index.py; docs_check reads the three | tools/docs_index.py
D-0302 | 2026-12-20 | Test | emulator copies (Emma 02) of the COMX test blocks live outside the repository (%LOCALAPPDATA%\B2B_comx35_emma, one copy for all blocks); .gitignore excludes tests/*/paste/**/work/; test files, emulator copies included, are Test's responsibility (user) | tests/PROCEDURE.md
D-0303 | 2026-12-20 | user | errors: trappable = 0 only where the dialect has a trapping mechanism and the error escapes it; dialects without one keep trappable = 1 and say "No statement traps errors" in the notes of ERRORS (replaces the Dartmouth all-zero line) | docs/schema/levels-and-dialects.md
D-0304 | 2026-12-20 | user | abbreviation rows already covered by key_code may be deleted after the owner checks them row by row (ZX80 now, FX-700P after moving the keys); rows are removed in the generator | docs/schema/operators-keywords-notation.md
