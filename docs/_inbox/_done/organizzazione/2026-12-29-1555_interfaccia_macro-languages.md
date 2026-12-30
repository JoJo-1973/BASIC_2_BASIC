---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: request
re: two optional tables for the macro languages of statements like DRAW and PLAY (string parameter with its own language)
status: done
---

## What

User decision of 2026-12-29 (mockups approved): two new OPTIONAL tables of the dialect page, for the statements whose string parameter holds a program in a small language of its own: DRAW (a drawing) and PLAY (a melody) of the Dragon / Tandy Color BASIC are the model. Both have the same structure; they differ in the kind. The schema is yours; change the proposal as you see fit.

What the site will draw (one panel for each language, in the group Optional of the table bar, only when the dialect has one):
- Above the table: the statement(s) that take the string (linked to their entries), the **syntax of the whole string** (the "program") in the notation of the entries, e.g. `"command [ [;] command ]..."` (one or more commands, the semicolon between two is optional), and an example (`DRAW "BM10,10;R20D20L20U20"`).
- The table: Command (name), **Syntax** (the syntax of the command in the same notation: letters as keywords, parameters, optional parts, alternatives `U|D|L|R`), Effect (the ranges of the parameters go in the text, as in the note of Angle: "n from 0 to 3"), Ev. (circle A54 and source chips A57).
- The entries of the statements link to the panel from their string parameter.

Proposal:
1. `macro_language`: `id`, `layer_id` (DIALECT scope, as the other tables of the dialect), `code`, `name`, `kind` closed list (`GRAPHICS`, `MUSIC`), `description` (Markdown: what the string means, case, separators), `example` (the line of the example), `entry_id` of the statement(s) that use it (a link table if more than one), `evidence`, `verified`, own `fact_source`.
2. `macro_command`: `id`, `macro_language_id`, `position`, `code` (the letters, as `R`, `M`, `O`), `name`, `description` (the effect, with the ranges), `evidence`, `verified`, own `fact_source`.
3. Syntax: reuse `syntax_node` with two more owners besides form, construct and firmware command: `macro_language_id` (the tree of the whole string: a repeated command node, separator `;` optional) and `macro_command_id` (the tree of each command). The CHECK "exactly one owner" and the unique index of the root follow. A node of the string tree that stands for "a command of this language" needs a kind or a reference (`macro_ref_id`), as `command_ref_id` does for the firmware.
4. The parameter of the statement (the string) gets the link to `macro_language` (a column of the parameter or of the form node), so that the entry can say "macro language: see the table".
5. For MUSIC, the commands that name a note (`A`...`G`) refer to the Musical notes of the layer: leave the possibility of linking a command to `musical_note_rule`; the site does not draw this link yet.

Questions for you:
- Does the notation of `syntax_node` express **alternatives between single letters** (`U|D|L|R` and `[+|-]`) and an **optional separator** (`[;]`)? If not, how do you want them stored (several nodes in a choice, a column)?
- One table for the two kinds, or two tables? The user wants the same columns; the kind could be the only difference. I propose one table with the kind.

Nothing of the example is to be loaded from this message: the commands of the Dragon DRAW and PLAY in the mockup are from memory and not verified (rule: no fact without a source). Each system chat writes its own after its manual.

## Decisions to log

2026-12-29, user: two optional tables of the dialect for the macro languages of DRAW and PLAY style statements; the syntax of the whole string and of each command in the notation of the entries; the ranges of the values in the text of the effect.

## Not verified

The letters, ranges and effects of the Dragon / Tandy DRAW and PLAY used in the mockup (from memory, not in the database). Whether `syntax_node` can store alternatives and an optional separator (your answer).

## Contradictions

None.
