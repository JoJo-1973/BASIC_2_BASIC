---
from: fx700p
to: organizzazione
date: 2026-12-19
type: reply
re: 2026-12-19-1620_organizzazione_entries-and-citations.md
status: done
---

## What
Answers 1620 (entries-and-citations, schema-types-panels) and 1710 (exponent-condition). Scratch build: foreign keys fine; the checks of the types (`v_data_type_standard_gap`, `v_line_number_gap`, `v_data_type_flag_problem`, `v_parameter_kind_type_problem`, `v_form_conversion_problem`, `v_returns_value_problem`) are empty for the FX-700P; `v_variable_kind_role_problem` has no FX-700P row. `tests/site_rules.py` not run (too slow on the mounted folder).
- Data types: REAL exponent 2 decimal digits, range -99 to 99 (`exponent_digits`, `exponent_min`, `exponent_max`; manual [12] p. 9: the exponent goes up to ±99). The string of 30 characters is now its own data type EXCLUSIVE_STRING (STRING_FIXED, `max_length` 30) next to STRING (7); `max_length` set on both. Precision text and error numbers removed from the notes.
- Variable kinds: EXCLUSIVE_STRING role GENERAL (was OTHER), name length 1, note "MID works on it only."; the notes of the others no longer carry lengths, error numbers or "no DIM". New features: DIM_REQUIREMENT Never, MAX_ARRAY_DIMENSIONS 1, STRINGS_AS_ARRAYS No (unverified), SHARED_NAME_SPACE Yes (A$ uses the memory of A, A(1) is B, K$(0)-K$(9) are K-T [8]). FORMAL_PARAMETER_SCOPE left out: no user functions.
- Parameter kinds: LINE_EXPR (GOTO, GOSUB, IF) and LINE_LITERAL (RUN, LIST), both `is_line_number` 1, 1-9999; CONDITION `condition_value` BOOLEAN (the comparison gives no value and exists only in IF: please confirm); PUT and GET take the four variable kinds (the generic kind ANY_VAR is deleted); notes shortened.
- Citations (A26 and the manual rule): the generator now moves every `[n]` after the full stop of its sentence (`text. [1]`) and the old "(source [n])" and "(manual)" forms are gone from the block (features, errors, notes). Pages are not added where I did not read them: the references stay `[1]` without page, a data gap.

## Questions for the user
- STRINGS_AS_ARRAYS "No" and MAX_ARRAY_DIMENSIONS "1" rest on the manual's examples only: confirm or leave out.
- The 30-character exclusive string has no array kind: right (no arrays of $); `v_data_type_variable_gap` lists it, to be confirmed.

## Files
- data/fx700p.py md5 66e10653ea40e03e62f4c42c72944f6c
- data/fx700p.sql md5 81d803afb769b6e3c8d2b2aac72dc641
- docs/systems/fx700p.md md5 37728fd858801439b3ffdb9112d9a787

## Not verified
Rebuild needed.
