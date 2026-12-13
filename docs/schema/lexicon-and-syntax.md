---
owner: chat "Documentazione"
scope: the lexical level (keywords, tokens, abbreviations, internal tokens) and the link between keywords and syntax trees; consolidated 2026-12-06 from the section "2. Lexicon and syntax are separate" of PROJECT.md
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Lexicon and syntax

## Two levels

- **Lexical level**: `keyword` (PRINT, GOTO, TO, STEP, THEN...), with `token` and `abbreviation`. `?` is the abbreviation of the keyword PRINT, not of the statement.
- **Syntactic level**: `entry` (the manual page: "FOR...TO...STEP", "NEXT", "MID$"), which uses the keywords through its own syntax tree.

## Matching across layers

- Entries that overlap between layers are matched by **name + category** (the MID$ function and the MID$ statement are different entries).
- Keywords are matched by their text.

## Tokens and abbreviations

- Tokens and abbreviations have an **optional** `machine_id`: empty = valid everywhere; set = valid for that machine, and it overrides (conservative assumption).
- Tokens are byte sequences in hexadecimal, so they also handle 2-byte tokens (e.g. `FE02`).
- `abbreviation.kind` = ABBREVIATION / SYMBOL / ALTERNATIVE_SPELLING: what the user types in place of a keyword, which has one token per value.
- How abbreviations are written for machines with a modified keyboard: `docs/schema/operators-keywords-notation.md`.

## Context tokens

- A keyword can have **several tokens on the same machine**, one per context (Apple I: `=` has five, `(` seven, `,` fifteen, PRINT three).
- `token.context` says where each is used (a few words; NULL = the only token); it is unique per keyword, machine and context.
- Within one layer, a machine (or the general tokens) cannot give the same hex value to two tokens (a trigger enforces it), so detokenizing stays possible.
- `syntax_node.token_id` (optional, KEYWORD nodes only, checked by a trigger) says which token a node of the tree uses, so PRINT of a string and PRINT of a number stay one form.
- `v_machine_token` returns one row per token (with `token_id` and `context`); a keyword without tokens has one row with hex_value NULL.
- Punctuation that has tokens (Apple I `(` and `,`) must be a keyword, not a LITERAL node. Aliases such as Apple I `#` and `<>` are a CHOICE of two KEYWORD nodes (no schema change).

## Internal tokens

- `internal_token` (layer, machine, hex value, name, role, payload) describes the markers written by the tokenizer that are not keywords: string delimiters, the marker of a variable or of a number.
- A hex value is either a keyword token or an internal token in a layer and machine. View: `v_dialect_internal_token`.

## Blocks

- Blocks are recorded in `block_structure` and `block_structure_part` (FOR to NEXT, GOSUB to RETURN, WHILE to WEND, DO to LOOP), see `docs/schema/control-structures.md`; `reference.kind` is only SEE_ALSO.

## Possible future use

- A **detokenizer** for .PRG files (tokenizing is not a goal).

## See also

- `docs/schema/entry-usage-and-implementation.md`, `docs/schema/keyboard-codes.md`, `docs/schema/variable-types-and-base-marks.md`, `docs/site/dialect-page-panels.md` (how tokens are shown).
