---
owner: chat "Organizzazione del database"
scope: returned value of functions and operators (the line "Returns:"); split from parameter-types-and-returns.md on 2026-12-27
status: stable
last_review: 2026-12-27
cap: 15 KB
---

# Returned value of functions and operators

## Returned value ("Returns:", rule of 2026-12-14)

Every form of a function or an operator has a line "Returns:" in the section Syntax, from `syntax_form.return_type_id` and `return_min` / `return_max` (with the inclusive flags): the name of the type of the dialect (the same as the column Type of the parameters), then, if the manual gives a range, in the format of the limits ("0-255", "-1 <= x <= 1"); strings "Maximum length: n characters" or "Any length" from the type. No description of the meaning: it is in the entry. A function that produces an effect and returns no value (TAB, SPC, AT) has `syntax_form.returns_value = 0` (default 1): the line is "Returns: no value", with no type or range (view `v_returns_value_problem` must be empty); the description says what it does and the notes where it can be used. A form with no type and `returns_value = 1` shows "Returns: not recorded" (gap); statements have no line. A function whose type depends on the argument has one form for each type. In a dialect whose relations exist only in the condition of IF (feature TRUE_VALUE "None"), the relational forms have `returns_value = 0` and the line reads "Returns: no value; usable only in the condition of IF." Elsewhere the relational and logical operators have a fixed text, with the values of the dialect features TRUE_VALUE and FALSE_VALUE: "Truth value: <true value> if true, <false value> otherwise." (the numeric range is not shown).

## See also

- Types, parameters and limits: `docs/schema/parameter-types-and-returns.md`.
