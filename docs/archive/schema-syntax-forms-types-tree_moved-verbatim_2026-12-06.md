---
owner: chat "Documentazione" (provisional; owner chat to be confirmed at migration)
scope: Syntax forms and actions, types and parameters, syntax tree; text moved verbatim from PROJECT.md, not yet consolidated
status: draft
last_review: 2026-12-06
cap: 15 KB
generated_by: docs_split.py
---

# Syntax forms and actions, types and parameters, syntax tree

<!-- moved verbatim from PROJECT.md (md5 21888ad83e026787ff5d21613940f87a), paragraph ids 27,28,29,30,31,32,33,34,35,36,37,38,39; phase 3 consolidates -->

## 3. Syntax forms and actions (the translator)

- An entry has one or more **syntax forms** (`syntax_form`).
- **Rule**: what changes the *action* becomes a separate form (plain LINE / `,B` / `,BF`). What only changes the *way of writing* is a choice inside the tree (relative or polar coordinates).
- **Actions** (`action`, grouped in `action_group`) are linked to forms by `form_action`, with `coverage` (`FULL` / `PARTIAL`) and notes (e.g. "relative coordinates"). **Notes per layer** (decision of the editor, 2026-11-29): a form inherited unchanged by several layers has one `form_action.notes` for all of them; when the behaviour differs from layer to layer (typically the tokens with `SYS_NO_EFFECT`: what the token does in version C is not what it does in D) the dialect chat writes one row of `form_action_note` (form_id, action_id, layer_id, notes) per layer that needs its own note, and keeps in `form_action.notes` only what is true for every layer (or nothing). A dialect shows the note of its last layer that has one (view `v_dialect_form_action_note`), otherwise `form_action.notes`. Do not write "Version C: ...; D: ..." in one note, and do not redefine an entry only to change its note.
- `v_equivalence` returns the forms of different dialects that share an action. `v_uncovered_action` returns the actions with **no equivalent** in the target dialect.
- **Every entry has an action** (decision of the editor, 2026-11-29): each syntax form of each entry must be linked to at least one action by `form_action`, whatever the dialect or the sources. If no action in the catalogue fits, the dialect chat does not invent a code and does not leave the form unlinked: it sends a request to the chat "Organizzazione del database" (owner of `data/base.sql`) with, for each missing action, a proposed code (GROUP_NAME style, e.g. `IO_PORT_OUT`), name, group, a one-line description, the syntax it covers and the entries that need it; the chat decides, adds it and replies with the ids. The same applies when the existing actions are not appropriate (too generic, a different meaning, only partial: then say so and propose the split or a new action). Forms without actions show in Diagnostics (*Gaps*); the check before closing a dialect is that the list is empty. **Tokens that exist but do nothing or are rejected** (undocumented or unimplemented) take the action `SYS_NO_EFFECT` (group SYSTEM, decision of the editor, 2026-11-29): it keeps the form linked without making it equivalent to anything; `v_equivalence`, `v_uncovered_action`, `v_equivalence_procedure` and `v_uncovered_action_all` leave it out, and the translator and the equivalents shown on the entry pages must do the same (otherwise every unimplemented token would be "equivalent" to every other).
- **Comparisons of numbers and of strings are different actions** (decision, 2026-11-22): `OP_EQ`, `OP_NE`, `OP_GT`, `OP_LT`, `OP_GE`, `OP_LE` compare numbers; `OP_STR_EQ`, `OP_STR_NE`, `OP_STR_GT`, `OP_STR_LT`, `OP_STR_GE`, `OP_STR_LE` compare strings (all in the group Comparisons). So a relation between strings has no false equivalent in a dialect whose relations take only numbers (Dartmouth editions 1-3 and Card BASIC). The relational operators of ZX80 and FX-700P have a form *Between numbers* and a form *Between strings*, one action each; Dartmouth's 4th edition redefines the six operators (REPLACE) with both forms ([4] p. 65: alphabetical order, trailing blanks ignored), the earlier editions keep the numeric form only.
- **Substrings** (decision, 2026-11-27): extracting a substring is `STR_SUBSTRING` in every dialect (FX-700P MID, Apple I `A$(m,n)`, later Spectrum and Atari), so the translator finds the equivalences; `STR_ASSIGN_FROM` (198) is the Apple I assignment `A$(m) = ...` (characters from m replaced).
- **Parentheses** have the action `OP_GROUP` ("Evaluate first (parentheses)", group Mathematics), so the `( )` entries of every dialect are no longer the only operators without an action.

Checked on the test data:

| From | To | Result |
|---|---|---|
| DRAW (Spectrum) | GW-BASIC | Line → LINE (PLOT_LINE); Arc → CIRCLE (PLOT_ARC) |
| CIRCLE (GW-BASIC) | Spectrum | Circle → CIRCLE; Arc → DRAW; Ellipse → **no equivalent** (PLOT_ELLIPSE) |

## 4. Types and parameters

**Data type, variable type and parameter type are three different things** (decision):

- **Data type** (`data_type`, follows the layers): the values. ZX80: integer [-32768, 32767]; string of any length, empty included. Suffix, type class, minimum, maximum, precision, bytes. **The limit that depends on the type comes from here** and is not repeated in the statements.
- **Variable type** (`variable_kind`, follows the layers): the variables, which also differ in their memory representation. Data type of the value or elements, number of dimensions (0 = scalar), naming rule in words and as an optional regular expression, name length without the type suffix: **maximum length** (`max_name_length`: 0 = no limit) and **significant characters** (`significant_chars`: 0 = all) — some dialects accept names of any length but only the first characters count, others count every character but limit the length (NULL = not entered), examples; the memory layout is in `variable_layout_field`. ZX80: numeric variable (letter followed by letters or digits, no length limit, all characters significant: `A`, `PIPPO24`), string variable (one letter + `$`, maximum length 1: `A$`, `Z$`), numeric array (one letter, maximum length 1, one dimension: `B(5)`, `F(12)`), loop control variable (one letter, maximum length 1); in all of them every character is significant. Memory layout entered for all of them.
- **Parameter type** (`parameter_kind`, follows the layers): what can be written for a parameter. A nature (LITERAL, EXPRESSION, CONDITION, VARIABLE, ARRAY_NAME, ARRAY_ELEMENT, FREE_TEXT, STATEMENT) plus a type class (for literals, expressions and conditions) or a variable type (for names; empty = any variable). ZX80, 12 types: numeric literal, string literal (in quotes), numeric expression, string expression, numeric variable name, string variable name, numeric array name (`B`), numeric array element (`B(3)`), loop control variable name, free text (after REM), statement (after THEN), condition (after IF). Some dialects write the array name with empty parentheses (`B()`): to be handled when such a dialect is entered.
- `type_class`: families shared by all dialects (NUMERIC, INTEGER, REAL, STRING, BOOLEAN, ANY). It does not follow the layers; it is used by data types and parameter types.
- **Truth values** (decision): a few dialects have a native **boolean** type (type class BOOLEAN, values TRUE/FALSE); most give numbers (of any numeric type) a boolean reading. Three dialect features with fixed codes (they follow the layers): `TRUE_VALUE` = value produced by a true comparison (-1 in many dialects, 1 in others), `FALSE_VALUE` = 0, `TRUTH_TEST` = how a value used as a condition is read (`NONZERO`: true if not 0). Some rare dialects also read the empty string `""` as false and a non-empty string as true. ZX80: -1, 0, `NONZERO`; AND, OR and NOT work bit by bit, so NOT 1 = -2 is true.
- **Condition** (decision): parameter type with nature CONDITION, for the places where a value is reduced to a truth value (after IF). It is usually a relational expression whose terms can also be strings (`A$="Y"`). ZX80: numeric condition, read with the truth test.
- BBC BASIC (to be checked when it is entered): TRUE and FALSE are keywords that behave like functions without arguments (they give -1 and 0) and cannot be assigned: `TRUE=5` is a relational expression, not an assignment.
- The parameter type is set on each **PARAMETER node** of the syntax tree (`syntax_node.parameter_kind_id`), not on the parameter: a parameter that accepts several types is a choice of nodes pointing to the same parameter (LET: numeric variable or array element = numeric expression, or string variable = string expression). When rendering, choices that look the same are written once, so the syntax stays `LET variable = expression`. The node has no parameter type only when the parameter is a construct.
- A parameter can be a **construct** (`construct_type_id`). **A form returns a concrete type** (`syntax_form.return_type_id`, with minimum and maximum: SIN → real, from −1 to 1).
- `parameter`: `conversion` (NONE / TRUNCATE / ROUND), `table_kind_id` (e.g. COLORS), `error_code` (e.g. ILLEGAL_QUANTITY: only the error given for a value that is **not allowed** for that parameter; errors due to the context, like ZX80 INPUT used as a command, go in `entry_error`: see *Errors of each entry*), `missing_line` for line numbers. The site shows the error as the dialect defines it (number and message, e.g. ZX80 NEXT: error 1 `1/n`).
- **Line numbers** (decision): the rules depend on the dialect and even on the statement (compare GOTO and LIST in Commodore BASIC). `parameter.missing_line` says what happens when the line does not exist: `NEXT_LINE` (the next existing line is used: ZX80 GO TO, GO SUB, RUN, LIST) or `ERROR`. The range of the program line numbers is a dialect feature (ZX80: 1-9999, entering line 0 gives an error); stricter ranges of a parameter go in `parameter_limit`.
- `parameter_limit`: limits imposed by the statement, with inclusive or exclusive bounds (RND: from 0 inclusive to 1 exclusive), optional `machine_id` (PLOT: screen size) and notes for limits that depend on the context (SCREEN mode).
- `allowed_value`: discrete, non-contiguous values.

## 5. Syntax tree

Each form (and each construct) has a tree in `syntax_node` (`parent_id`, `position`).

| Kind | Notation | Meaning |
|---|---|---|
| SEQUENCE | | children in a row |
| CHOICE | `< a \| b >` | exactly one of the children |
| OPTIONAL | `[ ]` | optional content |
| REPEAT | `x[,x]...` | repeated `min_occ`..`max_occ` times, with `separator` |
| LIST | `[a][,b][,c]` | optional children; separator **only between present items** |
| LITERAL | text | punctuation and prefixes (`,` `;` `(` `D` `U` `+`) |
| KEYWORD | text | reference to `keyword` |
| PARAMETER | name | reference to `parameter` |
| CONSTRUCT | | inserts a construct |

- The **parameter type** (expression, variable name, literal…) belongs to the **node**, not to the parameter: in DIRECTORY the same parameter *drive* is written `D0` (numeric literal, attached) or `D(DV)` (numeric expression in parentheses).
- `attached` = no space before. `meaning` explains literals that are not plain punctuation (`+` = relative position).
- In a LIST, a child can have its own separator: its first node has `only_if_preceded = 1` (e.g. `<ON | ,>` before the unit in DIRECTORY).
- Placeholder commas (BOX `,10,10,60,60,45,1`) are obtained by putting the literal **outside** the optional node.
- **Constructs**: reusable sub-grammars (e.g. COORDINATE in BASIC 3.5/7.0), which follow the layers. A parameter whose type is a construct is a single parameter: one component cannot be omitted while keeping the other.
- `original_syntax` keeps the manual's syntax together with the source. Manuals are imprecise (DIRECTORY): comparing it with the rebuilt one is useful information.

Examples rebuilt by `render_syntax.py` (from the test data and the ZX80):

```
BOX [color source], X1,Y1[,X2,Y2][,[angle][,paint]]
DIRECTORY [D<drive | (drive)>][<ON | ,> U<device number | (device number)>][,<wildcard | (wildcard)>]
INPUT[;] ["prompt"<; | ,>] variable[,variable]...
COORDINATE: <[+ | -]x,[+ | -]y | distance;angle>
PRINT [item][<; | ,>[item]]...      (ZX80)
```
