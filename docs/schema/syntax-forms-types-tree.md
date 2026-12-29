---
owner: chat "Organizzazione del database" (consolidated by "Documentazione" 2026-12-06)
scope: syntax forms and actions (the translator), formulaic parameter names pointer, the syntax tree and its node kinds; types, parameters and returned value are in parameter-types-and-returns.md; columns are in schema.sql
status: stable
last_review: 2026-12-27
cap: 15 KB
---

# Syntax forms and actions, types and parameters, syntax tree

## Syntax forms and actions (the translator)

- An entry has one or more **syntax forms** (`syntax_form`). What changes the *action* becomes a separate form (plain LINE / `,B` / `,BF`); what only changes the *way of writing* is a choice inside the tree (relative or polar coordinates).
- **Actions** (`action`, grouped in `action_group`; the catalogue is in `data/base.sql`) are linked to forms by `form_action` with `coverage` (`FULL` / `PARTIAL`) and notes (e.g. "relative coordinates"). **Notes per layer** (decision of the editor, 2026-11-29): a form inherited unchanged by several layers has one `form_action.notes` for all; when the behaviour differs from layer to layer (typically the tokens with `SYS_NO_EFFECT`: what the token does in version C is not what it does in D) the dialect chat writes one `form_action_note` row (form_id, action_id, layer_id, notes) per layer that needs its own note and keeps in `form_action.notes` only what is true for every layer (or nothing). A dialect shows the note of its last layer that has one (view `v_dialect_form_action_note`), otherwise `form_action.notes`. Do not write "Version C: ...; D: ..." in one note and do not redefine an entry only to change its note.
- `v_equivalence` returns the forms of different dialects that share an action. `v_uncovered_action` returns the actions with **no equivalent** in the target dialect. The variants that include procedures and firmware are in `firmware.md`.
- **Every entry has an action** (decision of the editor, 2026-11-29): each syntax form of each entry is linked to at least one action by `form_action`, whatever the dialect or sources. If no action fits, the dialect chat does not invent a code and does not leave the form unlinked: it sends a request to the chat "Organizzazione del database" (owner of `data/base.sql`) with, for each missing action, a proposed code (GROUP_NAME style, e.g. `IO_PORT_OUT`), name, group, a one-line description, the syntax it covers and the entries that need it; that chat decides, adds it and replies with the ids. The same applies when the existing actions are not appropriate (too generic, a different meaning, only partial: say so and propose the split or a new action). Forms without actions show in Diagnostics (*Gaps*); the check before closing a dialect is that the list is empty.
- **Storage and devices, families, deprecated actions**: `storage-actions.md`.
- **Tokens that exist but do nothing or are rejected** take the action `SYS_NO_EFFECT` (group SYSTEM, decision 2026-11-29): it keeps the form linked without making it equivalent to anything; `v_equivalence`, `v_uncovered_action`, `v_equivalence_procedure` and `v_uncovered_action_all` leave it out, and the translator and the entry pages do the same. Site display: `control-structures.md`.
- **Comparisons of numbers and of strings are different actions** (decision, 2026-11-22): `OP_EQ`, `OP_NE`, `OP_GT`, `OP_LT`, `OP_GE`, `OP_LE` compare numbers; `OP_STR_EQ`, `OP_STR_NE`, `OP_STR_GT`, `OP_STR_LT`, `OP_STR_GE`, `OP_STR_LE` compare strings (group Comparisons). A relation between strings has no false equivalent in a dialect whose relations take only numbers (Dartmouth editions 1-3 and Card BASIC). ZX80 and FX-700P relational operators have a form *Between numbers* and a form *Between strings*, one action each; Dartmouth's 4th edition REPLACEs the six operators with both forms ([4] p. 65: alphabetical order, trailing blanks ignored).
- **Substrings** (decision, 2026-11-27): extracting a substring is `STR_SUBSTRING` in every dialect (FX-700P MID, Apple I `A$(m,n)`, later Spectrum and Atari); `STR_ASSIGN_FROM` is the Apple I assignment `A$(m) = ...` (characters from m replaced).
- **Parentheses** have the action `OP_GROUP` ("Evaluate first (parentheses)", group Mathematics), so the `( )` entries of every dialect have an action.

- **Evidence** (user decision 2026-12-27): `form_action` carries `evidence` (MANUAL / TESTED / INFERRED, never NULL once the owner has filled it; see the paragraph "Evidence" of `docs/rules/project-rules.md`): how it is known that the form performs the action (`coverage`), from a manual or from a test.

## Formulaic parameter names

See docs/schema/formulaic-parameters.md (rule of 2026-12-13): names and descriptions fixed for the statements and functions that mean the same in every dialect.

## Types, parameters and returned value

See docs/schema/parameter-types-and-returns.md (data and parameter types, truth values, parameters and limits, the line "Returns:").

## Syntax tree

Each form (and each construct, and each firmware command: `firmware.md`) has a tree in `syntax_node` (`parent_id`, `position`).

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
| COMMAND | name | a command of the same firmware (firmware trees only) |

- The **parameter type** belongs to the **node**: in DIRECTORY the same parameter *drive* is written `D0` (numeric literal, attached) or `D(DV)` (numeric expression in parentheses).
- `attached` = no space before. `meaning` explains literals that are not plain punctuation (`+` = relative position).
- In a LIST a child can have its own separator: its first node has `only_if_preceded = 1` (e.g. `<ON | ,>` before the unit in DIRECTORY).
- Placeholder commas (BOX `,10,10,60,60,45,1`) are obtained by putting the literal **outside** the optional node.
- **Constructs**: reusable sub-grammars (e.g. COORDINATE in BASIC 3.5/7.0), which follow the layers. A parameter whose type is a construct is a single parameter: one component cannot be omitted while keeping the other. The `construct` table is empty today (no dialect uses one yet).
- `original_syntax` keeps the manual's syntax with the source. Manuals are imprecise: comparing it with the rebuilt one is useful information.
- Why the manual syntax differs from the rebuilt one is a proved and verified fact like any other (D-0484): table `syntax_difference`, one row per form (`form_id` UNIQUE) with `kind` (closed list MANUAL_ERROR = the manual is wrong; MANUAL_OMISSION = the manual leaves out something the machine accepts; NOTATION = same syntax in another notation; VERSION = the manual describes another version of the dialect or ROM; EXAMPLE = the manual prints a worked example or a typical statement where the rebuilt syntax names the general form (D-0485); OTHER), `description` (English: what differs and what the machine does; a test case id if tested; references only as `[N] locator`), `evidence` and `verified`. The source is a `fact_source` row ('syntax_difference', id) or a `[N] locator` in the description. The comparison itself stays with the site (build time); this table holds what is known and how.
- `render_syntax.py` rebuilds the syntax text from the tree. Notation examples: `INPUT[;] ["prompt"<; | ,>] variable[,variable]...`, `PRINT [item][<; | ,>[item]]...` (ZX80), `COORDINATE: <[+ | -]x,[+ | -]y | distance;angle>`. The earlier BOX, DIRECTORY and DRAW/CIRCLE examples came from test data that is no longer in the database.
