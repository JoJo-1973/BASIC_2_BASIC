---
owner: chat "Documentazione"
scope: operator precedence and classes, keyword abbreviations as key combinations, repeat notation, the RESERVED_VARIABLE category; facts of the tables stay in schema.sql and data/base.sql
status: stable
last_review: 2026-12-06
cap: 15 KB
---

# Operators, keyword abbreviations and notation

## Precedence

- `syntax_form.precedence` is the precedence of an operator in the dialect: a higher number is evaluated first (as in the manuals).
- It belongs to the form, because the same symbol can have different precedences (ZX80: unary `-` 9, binary 6).

## Operator class

- `operator_class` (vocabulary in `data/base.sql`) and `syntax_form.operator_class_id`: Arithmetic, Bitwise, Conditional, Logical, Memory, Relational, String, Grouping.
- The class belongs to the form: `+` is arithmetic and string; AND is bitwise, logical or conditional depending on the dialect.
- **Conditional** (ZX81, ZX Spectrum), with TRUE = -1 and FALSE = 0: TRUE AND e = e, FALSE AND e = FALSE, TRUE OR e = TRUE, FALSE OR e = e, NOT TRUE = FALSE, NOT FALSE = TRUE, in general NOT e = -e-1.

## Abbreviations as key combinations

On machines where a keyword is entered with a base key and modifiers (ZX80, ZX81, ZX Spectrum...), the `abbreviation` of the keyword is the key combination that types it:

1. single key: the main symbol of the key, in upper case (`L`);
2. modified key: modifier name ` + ` key (`SHIFT + L`);
3. modified key with a change of mode: the mode-change combination, `, `, then the modified key (ZX Spectrum INVERSE: `CAPS SHIFT + SYMBOL SHIFT, SYMBOL SHIFT + M`).

- The abbreviation belongs to the **keyword**, not to the entry: FOR...TO has one abbreviation for FOR and one for TO. Every keyword, symbols included, can have one.
- Where a keyword has no abbreviation (e.g. ZX80 functions, typed letter by letter), its abbreviation is the **empty string**; the site shows it as "none".

## Repeat notation

- `x[,x]...`: the expression in brackets can be repeated.

## Entry categories

- `RESERVED_VARIABLE` ("Reserved variable", id 6, in `data/base.sql`) is a category distinct from `SYSTEM_VARIABLE`.

## See also

- `docs/schema/features-and-examples.md`; ZX80 application of these rules in `docs/systems/zx80.md`.
