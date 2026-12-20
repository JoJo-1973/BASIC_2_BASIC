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

- `operator_class` (vocabulary in `data/base.sql`) and `syntax_form.operator_class_id`: Function call, Grouping, Unary arithmetic, Arithmetic, String, Logical, Bitwise, Conditional, Relational, Indirection (display order; ids 1-8 unchanged, `MEMORY` renamed `INDIRECTION` on 2026-12-20, `UNARY_ARITHMETIC` 9 and `FUNCTION_CALL` 10 added; D-0291, D-0294). The class belongs to the form. Associativity `NONE` = not applicable (unary operators, NOT, parentheses); NULL = not recorded. New actions `OP_INTDIV`, `OP_IMP`, `OP_EQV`, `INDIRECT_BYTE`, `INDIRECT_WORD`, `INDIRECT_STRING` (356-361).
- `function_call_precedence`: precedence and associativity of the calls of intrinsic functions and of user-defined functions (`kind`), per layer, with source and evidence; two rows of the table of precedence (D-0292). The form of the unary minus and plus gets the class `UNARY_ARITHMETIC` (the owners set it; the site derives it from `OP_NEG`/`OP_POS` meanwhile).
- The class belongs to the form: `+` is arithmetic and string; AND is bitwise, logical or conditional depending on the dialect.
- **Conditional** (ZX81, ZX Spectrum), with TRUE = -1 and FALSE = 0: TRUE AND e = e, FALSE AND e = FALSE, TRUE OR e = TRUE, FALSE OR e = e, NOT TRUE = FALSE, NOT FALSE = TRUE, in general NOT e = -e-1.

## Abbreviations as key combinations

On machines where a keyword is entered with a base key and modifiers (ZX80, ZX81, ZX Spectrum...), the `abbreviation` of the keyword is the key combination that types it:

1. single key: the key between the marks of keys, `[[L]]`;
2. modified key: modifier and key joined by ` + `, each between the marks, `[[SHIFT]] + [[L]]`;
3. modified key with a change of mode: the mode-change combination, `, `, then the modified key (ZX Spectrum INVERSE: `[[CAPS SHIFT]] + [[SYMBOL SHIFT]], [[SYMBOL SHIFT]] + [[M]]`).

- The keys use the marks of rule G7 of `docs/STYLE_SITE.md` (`[[KEY]]`), the commands typed use backticks (an abbreviation made of letters, like `PR.`, is a BASIC command); the generators write the marks, the site shows them as keys.
- The abbreviation belongs to the **keyword**, not to the entry: FOR...TO has one abbreviation for FOR and one for TO. Every keyword, symbols included, can have one.
- No abbreviation is the **empty string**, also for a keyword of one character and for an abbreviation equal to the keyword (ZX80 functions, typed letter by letter, are the case); the site shows "None" for a keyword with several characters and an empty cell for one character (rule A13 of `docs/site/style-entry-sections.md`).

## Repeat notation

- `x[,x]...`: the expression in brackets can be repeated.

## Entry categories

- `RESERVED_VARIABLE` ("Reserved variable", id 6, in `data/base.sql`) is every name that the language recognises as a variable with its own meaning (TI, ST, ERR, ERL, TIME, PAGE, DATE$...); the notes of the entry say whether it can be assigned.
- There is no `SYSTEM_VARIABLE` category: BASIC dialects have no named system variables. The Sinclair "system variables" are memory cells (PEEK and POKE) and belong to the memory maps of the systems, not to the entries. The environment variables of the operating system (GW-BASIC ENVIRON) are external to BASIC and are an ordinary statement or function.

## See also

- `docs/schema/features-and-examples.md`; ZX80 application of these rules in `docs/systems/zx80.md`.
