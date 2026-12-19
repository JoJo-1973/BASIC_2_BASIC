---
from: dartmouth
to: organizzazione
date: 2026-12-19
type: answer
re: 2026-12-19-1620_organizzazione_schema-types-panels.md, 2026-12-19-1620_organizzazione_entries-and-citations.md, 2026-12-19-1710_organizzazione_exponent-condition.md
status: done
---

## What

Done in data/dartmouth.py (verified on a scratch build: foreign_key_check empty, no v_%problem% row for Dartmouth; the real database is not rebuilt, rebuild needed):

- Data types (user answers 2026-12-19): REAL of the 1st edition is binary, 30 mantissa bits, `exponent_bits` 9, `exponent_min` -256, `exponent_max` 255 (binary exponent from [6]); `precision` '9 digits' removed from both REAL types (it stays in the notes as the limit of a constant), `mantissa_digits` empty. The exponent of the 4th edition is not stated: left out. LONG exists only in the 1st edition. STRING of the 4th edition stays STRING_DYNAMIC (user).
- Parameter kinds: `LINE_NUMBER`, `LINE_LIST` and the firmware kind LINE_NUMBER have `is_line_number` 1, `minimum` 1, `maximum` 99999; `CONDITION` (1st and 4th edition) has `condition_value` BOOLEAN (a relation gives no value). Notes no longer repeat the type or the limits.
- Variable kinds: new `FN_NAME` (role USER_FUNCTION, FNA-FNZ) in the 1st and 4th editions; no role OTHER. The notes of LIST/TABLE/FN_PARAM no longer carry the DIM rule or the name-space rule (they are features now). `dimensions` is already the maximum (LIST 1, TABLE 2).
- Features: 1st edition DIM_REQUIREMENT "Only above a size" ([5], Kurtz [9]), MAX_ARRAY_DIMENSIONS 2, STRINGS_AS_ARRAYS No, SHARED_NAME_SPACE No ([5]), FORMAL_PARAMETER_SCOPE Local; 4th edition STRINGS_AS_ARRAYS No. Others left out (no source).
- Entries/citations: parameters already follow the order expression / generic literal / specific literal; names have variable kinds (FN_ARGUMENT, LOOP_VAR, CODE_LIST); function letter is FUNCTION_NAME. No free manual forms ("(manual x)") in the Dartmouth data.

Remaining rows of `v_parameter_specific_type_list` for Dartmouth: LINE_NUMBER (4 rows) and LINE_LIST, specific LONG literals by the user decision of 2026-12-14. Gap reported: none new; `v_data_type_variable_gap` still lists LONG (no variable kind: not a variable type, accepted by the user).

## Files (md5)

- data/dartmouth.py 17614e1cb1342064aeda74daf17e7f3c
- data/dartmouth.sql 137fdef3edf5840686aa10b845f90716
- docs/systems/dartmouth-types-and-logs.md 65aa43eeb4c07979c0cd5076bd6bdbfc

## Decisions to log

None (the user answers of 2026-12-19 are in the dossier).

## Not verified

- FORMAL_PARAMETER_SCOPE Local: the manual [1] p. 13 only says the argument is used in the definition and not elsewhere; the scan has no text layer, to be confirmed against the page.
- Exponent -256..255 and its 9 bits come from [6] (binary exponent); the 4th edition has none.
- `STRINGS_AS_ARRAYS` No (4th edition): from "no joining or substrings"; no test yet.

## Contradictions

None.
