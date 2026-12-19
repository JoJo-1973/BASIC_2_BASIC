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
| `docs/decisions/process.md` | Process: documentation, files, repository, ids and chats | 42 |
| `docs/decisions/schema.md` | Schema and database: tables, vocabularies, glyphs and Unicode | 19 |
| `docs/decisions/schema-entries-and-types.md` | Schema: actions, entries, firmware, types (newer decisions) | 34 |
| `docs/decisions/site.md` | Site: design, machine page, style rules | 36 |
| `docs/decisions/site-entry-page.md` | Site: entry page (rules A7 to A22 and later) | 34 |
| `docs/decisions/systems.md` | Systems: decisions and facts of each machine and dialect | 46 |
| `docs/decisions/taxonomy.md` | Taxonomy and lineage | 7 |
| `docs/decisions/tests.md` | Tests and verification | 9 |

## Newest decisions

D-0249 | 2026-12-17 | Test | behavioural checks of data types, variable kinds, parameter kinds and conversions are task 10 of the test suites (items type:, variable:, parameter:, conversion: in tests/coverage/<DIALECT>.json); the static gap and problem views of docs/rules/types-filling-order.md remain the form check | docs/rules/test-suites.md
D-0250 | 2026-12-17 | user | optional table kinds: column table_kind.is_optional = 1 for DEVICE_CODES (user), COLORS and MUSICAL_NOTES (as in the approved mockup); no gap when a dialect has no rows | docs/schema/action-rules-and-special-entries.md
D-0251 | 2026-12-14 | user | Altair FLOAT32 is signed with a 24-bit mantissa and is SINGLE; ASC gives SINGLE; the 2.0 string is STRING_DYNAMIC | docs/systems/altair.md
D-0252 | 2026-12-17 | user | Dartmouth REAL is signed; COMX-35 INT32 and FLOAT are signed | docs/rules/types-filling-order.md
D-0253 | 2026-12-18 | user | Dartmouth data type LONG (line numbers) has no variable kind: accepted (1st-edition layer, only line-number literals; the row stays in the gap list v_data_type_variable_gap) | docs/systems/dartmouth.md
D-0254 | 2026-12-18 | Dartmouth | no_errors = 1 for Dartmouth REM and STOP (1st edition REM; 2nd edition and Card STOP; tests of DTSS-Win, INFERRED) | docs/systems/dartmouth.md
D-0255 | 2026-12-18 | user | Dartmouth: the overflow results of DTSS-Win (T351, T353, T569-T572: no message, wrong value) are most likely an inexactness of the simulator; the OVERFLOW error of the manual (3rd edition, p. 37) stands, with the observation in its text; not checked on the real machine | docs/systems/dartmouth-types-and-logs.md
D-0256 | 2026-12-18 | Test | COMX-35 test blocks: the examples of the layer COMX35_V100_core run in blocks (B01 functions, B02 operators, B03 programs, B04 commands, B05 hardware, B06 RENUMBER, B07 colours, B00 errors), one folder and one RUN_ALL.ps1 each; a block is run and read alone | tests/PROCEDURE.md
D-0257 | 2026-12-18 | Test | COMX-35 errors are read from the screenshot with no printer card: with the printer on, an error switches the printer off, eats the next keys and its text never reaches the printer file | tests/PROCEDURE.md
D-0258 | 2026-12-18 | Test | the timeout of RUN_ALL.ps1 is 30 s (a normal case takes about 11 s); COMX-35 cases count as coverage only for COMX35_BASIC_V100 and COMX35_BASIC_V100_EXPBOX | tests/PROCEDURE.md
D-0259 | 2026-12-18 | Test | DTSS-Win T568..T572 (overflow of *, +, -, /): no message, wrong value (0, first operand, dividend); the GE-235 emulator v5 follows DTSS-Win (see D-0255 for the OVERFLOW error of the data) | tests/dartmouth/CHECKLIST.md
D-0260 | 2026-12-18 | Test | test case ids of the COMX-35 suite are XB<n> (coverage), XT<n> (retests and tape), XM<n> (mysteries), XC<n> (closing); a new case is appended at the end of its generator so that earlier ids and file ids (C<nnn>, names.json) do not move | tests/PROCEDURE.md
D-0261 | 2026-12-18 | Test | a coverage item that a case cannot reach (UNTRIED in gen_comx35_coverage_cases.py) is left out of the covers of that case and a later block covers it; RENUMBER E63 (not enough memory) is not tried | tests/PROCEDURE.md
D-0262 | 2026-12-18 | Test | COMX-35 tape cases: the XML cassette element takes dirname and filename tape.wav (case field cassette); a loading case reads the tape of another with cassette_dir | tests/PROCEDURE.md
D-0263 | 2026-12-18 | COMX-35 | errors observed on the machine are entered as TESTED rows next to the ROM rows; where they disagree both stay and the cause says so | docs/systems/comx35.md
D-0264 | 2026-12-18 | GE-235 | GE-235 emulator, trap off: overflow in multiply gives 0, in add, subtract and divide it leaves the first operand (INFERRED from DTSS-Win T351, T353, T569..T572) | docs/systems/ge235.md
D-0265 | 2026-12-18 | user | the maximum length of a program line, in characters and in tokens, is a dialect feature (LINE_MAX_CHARS, LINE_MAX_TOKENS) in the section Program lines and statements | data/base.sql
D-0266 | 2026-12-19 | user | Data types panel: no separate Type column, the column Standard type (shared list of nine) is the type; column Dialect name keeps the original name; Apple I LINE16 is a parameter type, not a data type | docs/_inbox/organizzazione/2026-12-19-1045_interfaccia_data-types-panel.md
D-0267 | 2026-12-19 | user | Data types panel: column Exponent for floating-point types (exponent bits to add to the schema) | docs/_inbox/organizzazione/2026-12-19-1045_interfaccia_data-types-panel.md
D-0268 | 2026-12-19 | user | Data types panel approved: columns Standard type, Class (Integer, Real, Character string, Boolean; no free dialect name), Suffix, Bits, Range, Mantissa, Exponent, Format, Signed, Notes; implementation after the three panels are settled | docs/_inbox/organizzazione/2026-12-19-1045_interfaccia_data-types-panel.md
D-0269 | 2026-12-19 | user | Variable types panel: columns Standard type, Form, Role, Name (rule only, no suffix), Max. length, Significant, Examples, Notes; no memory layout in the notes; DIM requirement of arrays becomes a characteristic | docs/_inbox/organizzazione/2026-12-19-1235_interfaccia_variable-types-panel.md
D-0270 | 2026-12-19 | user | characteristics to add: Maximum array dimensions (dimensions is a maximum), Strings as arrays of characters (to be verified by the test chat); Variable types panel shows the label "also an array of characters" in the Form cell | docs/_inbox/organizzazione/2026-12-19-1235_interfaccia_variable-types-panel.md
D-0271 | 2026-12-19 | user | the test of strings as arrays of characters is a mandatory check of the test suite (all dialects) | docs/_inbox/test/2026-12-19-1255_interfaccia_mandatory-check.md
D-0272 | 2026-12-19 | user | G15 no redundancy: a note never repeats what another column, another table or the data model says (cases of Apple I and ZX80 variable kinds listed) | docs/STYLE_SITE.md
D-0273 | 2026-12-19 | user | variable role OTHER is not valid (to replace case by case); characteristics Scope of formal parameters and Shared name space (scalars, arrays, functions) | docs/_inbox/organizzazione/2026-12-19-1235_interfaccia_variable-types-panel.md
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
