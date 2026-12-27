---
owner: chat "Documentazione" (rule specified by the user and written by "Organizzazione del database", 2026-12-14)
scope: order in which a dialect chat fills the types: standard type, flags, variable kinds, parameter kinds, line numbers, conversions; the model itself is in docs/schema/parameter-types-and-returns.md
status: stable
last_review: 2026-12-17
cap: 15 KB
---

# Filling the types of a dialect: order

The formal model (nine standard types, properties, variable kinds, parameter kinds) is in `docs/schema/parameter-types-and-returns.md`, section "Formal model of types". A case that the model does not cover is not invented: ask the user.

Fill in this order; each step has a list (view) of the gaps:

1. **Standard type of every data type**: `data_type.standard_type_id` (BOOLEAN, CHAR, INTEGER, LONG, LONGLONG, SINGLE, DOUBLE, STRING_FIXED, STRING_DYNAMIC). A 40-bit floating point is SINGLE; BCD is a representation, so a BCD number is the integer type that holds it. Gaps: `v_data_type_standard_gap` (a NULL means that none corresponds: ask the user).
2. **Flags of the data type**: `bytes`, `is_signed` (starts NULL with `signed_evidence`; only the user marks it verified), `mantissa_bits` (the real width of the type in the dialect: 24 in Altair, 30 in Dartmouth 1st edition, not the nominal 23 of SINGLE), `mantissa_bits_alt`, `mantissa_digits`, `is_bcd`, `point_kind` (FIXED or FLOATING, real types only). Gaps: `v_data_type_numeric_gap`; `v_data_type_flag_problem` must be empty.
3. **Variable kinds**: a scalar kind for each data type and, where the dialect has arrays, an indexed kind; `variable_kind.role` is GENERAL, LOOP_CONTROL, FORMAL_PARAMETER or OTHER. Gaps: `v_data_type_variable_gap` (the owner confirms; ZX80 has no string arrays).
4. **Parameter kinds**, choosing in this order: numeric or string expression; if the command does not accept expressions, the generic literal (`data_type_id` NULL); if it does not accept generic literals, the literal of the specific type (`parameter_kind.data_type_id`). Check `v_parameter_specific_type_list`: the owners confirm every row. Natures added on 2026-12-14: FUNCTION_NAME, PROGRAM_AREA.
5. **Line numbers**: `parameter.is_line_number = 1`; gaps in `v_line_number_gap`; the range goes in `parameter_limit`.
6. **Conversions**: a function is a conversion only with rows in `form_conversion` (form, from, to, mode).

Every row written carries its source and its `evidence` (see `docs/rules/data-generators.md`).

Before reporting, run `python tools/docs_check.py` and the check of the database views of the steps above (all gap lists reviewed with the user).
