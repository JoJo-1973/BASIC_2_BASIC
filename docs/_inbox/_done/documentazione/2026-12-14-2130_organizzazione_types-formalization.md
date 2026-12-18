---
from: organizzazione
to: documentazione
date: 2026-12-14
type: info
re: -
status: done
---

## What

Formal model of data, variable and parameter types (user specification 2026-12-14): see docs/schema/parameter-types-and-returns.md, section Formal model. Please put the rule in docs/rules (fill order: standard type, flags, variable kinds, parameter kinds) and log the decisions.

## Decisions to log

- 2026-12-14: nine standard types shared by all dialects (`standard_type`); `data_type` gets `standard_type_id`, `is_bcd`, `point_kind`, mantissa fields, `is_signed` (to verify); `parameter_kind.data_type_id` for specific literals; `parameter.is_line_number`; `form_conversion` for conversion functions; `variable_kind.role`.
- 2026-12-14: FX-700P real type: floating point, decimal mantissa (user).

## Not verified

Nothing.

## Contradictions

None.
