---
owner: chat "Documentazione"
scope: how the type of a variable is fixed (suffix, DEFxxx declarations, default) and numeric constants with a base mark; consolidated 2026-12-06 from PROJECT.md (decisions of the database chat, 2026-12-04, requests of the COMX-35 chat; valid for every dialect)
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Variable types and constants with a base mark

## Type of the variables

Three ways fix the type of a variable, in this order:

1. the suffix of the name (`data_type.suffix`: `%`, `$`, `!`, `#`; feature code `BY_SUFFIX`);
2. a declaration by initial letter (`DEFINT`, `DEFSNG`, `DEFDBL`, `DEFLNG`, `DEFSTR`: table `type_declaration`);
3. the default of the dialect (feature `DEFAULT_NUMERIC_TYPE`).

- The DEFxxx statements stay normal entries. One `type_declaration` row per entry says which `data_type` it gives and how:
  - `selection`: LETTER_RANGE (`DEFINT A-C,X`), UP_TO_LETTER (`DEFINT X` means A..X), ALL_LETTERS (no argument), ALL_OR_UP_TO_LETTER (both, as in the COMX-35);
  - `reset_by`: what puts the declarations back (NEW, CLEAR, RUN...);
  - `must_end_line`.
- The rows follow the entries and so the layers (view `v_dialect_type_declaration`); a dialect without declarations has no rows.
- A variable kind whose type can be changed is found by joining `variable_kind.data_type_id` with the types that a declaration gives: there is no extra column in `variable_kind`.
- Conversion functions (INUM, FVAL, CINT, CSNG...) are normal entries.
- Features of the section "Variable types" (definitions in `data/base.sql`): `DEFAULT_NUMERIC_TYPE`, `TYPE_DECLARATION` (a MULTI kind, one row per code: NONE, BY_INITIAL_LETTER (DEFxxx), BY_SUFFIX (last character of the name), BY_DECLARATION, NOT_STATED; consistent with the rows of `type_declaration`), `MIXED_NUMERIC_MODES` (closed list AUTOMATIC, ERROR, NOT_APPLICABLE (one numeric type only), NOT_STATED; about expressions mixing numeric types, not about parameters, which is `INTEGER_CONVERSION`; D-0443).

## Numeric constants with a base mark

- They are described by `parameter_kind_base_mark`, which also serves the constants written inside an expression: a mark on a kind of nature EXPRESSION says that the numeric constants of that expression can have the prefix; the kind keeps `radix` 10 for the unmarked form.
- Columns: `end_mark` (closing mark, PREFIX only: the `\` after `\10011010\`), `min_digits`, `max_digits`, `value_bits` (width of the value), `internal_token_id` (the marker the tokenizer writes in the line, table `internal_token`), `error_code` (invalid digit), `evidence` (MANUAL / TESTED / INFERRED, per row: `verified` stays a flag of examples and features).
- COMX-35: `#` (radix 16, 8 bits), `@` (16, 16 bits), `\` (2, 8 bits, end mark `\`, error 38).
- Other dialects with such marks use the same structure. Altair BASIC has none: the check for `&H` and `&O` constants was negative (chat Altair, 2026-12-06), and the database has base marks only in the COMX-35 layers.

## See also

- `docs/schema/syntax-forms-types-tree.md`, `docs/schema/lexicon-and-syntax.md` (internal tokens).
