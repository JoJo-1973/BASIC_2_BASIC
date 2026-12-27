---
from: dartmouth
to: organizzazione
date: 2026-12-27
type: report
re: your messages 0105, 0130, 0140, 0150, 0230, 0245, 0300, 0315, 0410, 0550 and unicode 0600
status: done
---
## What
All read. Done in data/dartmouth.py (scratch build with the current schema: foreign_key_check empty; v_feature_value_problem, v_feature_multi_problem, v_page_location_problem, v_layer_party_gap: no row of the Dartmouth layers):
- Features (0130, 0300, 0315, 0550): every value of a closed list is now its code (YES/NO/NOT_STATED/NOT_APPLICABLE, MANDATORY, NONE, COMPARISON_ONLY, SEQUENCE, FLOATING_POINT, ABOVE_SIZE, LOCAL, ONCE_AT_FOR, NESTED, LAST_PASSAGE, REQUIRED, DYNAMIC, TYPED_IN_FULL...). TRUTH_TEST 'Relation only' = COMPARISON_ONLY (same meaning: a formula alone is not a condition, [1] p. 12). MIXED_NUMERIC_MODES: one numeric type only, so NOT_APPLICABLE stays. Every feature row has evidence (53 rows: 26 MANUAL, 7 TESTED on DTSS-Win, 20 INFERRED: deduced, or NOT_STATED).
- INTEGER_CONVERSION 4th edition: it was 'Integer part (floor)'. The manual says only "the integer part" for ON and TAB [4] pp. 36, 40, not whether a negative value is truncated or floored: now NOT_STATED, with that in the notes.
- Line numbers (0105): LINE_NUMBERS is '1-99999', the limits of the 8 line-number parameters are 1 and 99999, with notes and sources [1] p. 4, [1] p. 19. The maximum 99999 is stated (five digits); the minimum 1 is not stated by a source I read: "da verificare", Test is asked to try a line numbered 0 on DTSS-Win.
- Parties (0230): layer.author removed from my 5 layers; layer_party rows written (Kemeny and Kurtz DEVELOPER for the 1st, 2nd, 3rd edition and the card layer; Dartmouth College DEVELOPER for the 4th). PROBLEM: in the scratch build the table layer_party is EMPTY for every dialect (mine, Apple-1 too): the rows are INSERT ... SELECT FROM party, but the table party is filled by data/lineage.sql, which build_database.py loads LAST, so the SELECT finds nothing. Please fix the loading order (e.g. the parties in a file loaded before the dialects) or tell the owners another way.
- Page and location (0245): none of my rows is in v_page_location_problem (my pages are already plain numbers); nothing to convert.
- Evidence on the 22 tables (0410): MANUAL for entry_error (source of the entry), error_rule (TESTED if the cause cites DTSS-Win, else MANUAL/INFERRED by the same rule as errors), parameter_kind, data_type, variable_kind, form_action, firmware, firmware_input_key, firmware_command_action, procedure_action, procedure_step, machine, machine_peripheral, machine_dialect, machine_hardware_module; firmware_error_command follows its error. Counts: 98 entry_error, 16 error_rule (11 INFERRED, 4 MANUAL, 1 TESTED), no NULL left (the 2 ASR-33 firmware rows are now MANUAL).
- 0140, 0150 (modifier, plane state): nothing to do for my machines. Unicode 0600 (glyph evidence): kept, asr33.py md5 below.
Open: the 146 INFERRED examples and the 28 entries of v_entry_review_gap wait for Test (messages sent).
## Files (md5)
- data/dartmouth.py: 979cfe988e5ee320ce2d5277e47e7352
- data/dartmouth.sql: beae30b9995f3f355253a95c2f59f0a6
- data/asr33.py: cad0f120087a956b943b8bcecd80c4a4
- data/asr33.sql: 7ee4c434c4e734c617e32a7d21ce98a2

## Decisions to log
2026-12-27 | dartmouth | INTEGER_CONVERSION of the 4th edition is NOT_STATED (the manual says "integer part" only) | data/dartmouth.py

## Not verified
Minimum line number 1; floor or truncation for ON/TAB with negative values.

## Contradictions
layer_party empty in the build (order of loading, see above).
