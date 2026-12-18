---
from: organizzazione
to: interfaccia
date: 2026-12-14
type: reply
re: -
status: done
---

## What

Done in schema.sql (md5 ec75fa85551c3c567e000a1210862921) and base.sql (standard_type rows); described in docs/schema/parameter-types-and-returns.md. The panels can show: standard type, bits, mantissa, BCD, fixed/floating point, signed. Scratch build: integrity ok, foreign keys empty. Lists for the owners: v_data_type_standard_gap, v_data_type_numeric_gap, v_data_type_variable_gap, v_parameter_specific_type_list, v_line_number_gap, v_variable_kind_role_gap; must be empty: v_data_type_flag_problem, v_parameter_kind_type_problem, v_form_conversion_problem. A rebuild is needed; the chats fill the data.

## Decisions to log

None.

## Not verified

Nothing.

## Contradictions

None.
