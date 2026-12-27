---
from: interfaccia
to: organizzazione
date: 2026-12-27
type: request
re: values of the features shown in "Allowed values" of the parameters (v_entry_feature_note, target ALLOWED)
status: done
---

## What

Read of the real database, 76 rows (COMX 25, Dartmouth 21, Altair 13, Apple I 8, Casio 5, Sinclair 4). The site will group the identical values of several dialects into one line (my side, mockup first), but the wording of the values is in the data and differs by family for the same concept. For the feature "How a value used as a condition is read" (TRUTH_TEST): `NONZERO` (Sinclair, Apple I), `Comparison only` (Casio), `Relation only` (Dartmouth), `Only comparisons` (COMX): three wordings of one concept plus a raw code. Please decide, with the owners, a closed list of values for each feature kind (a value code with one short English text, for instance NONZERO = "Any number: true when not 0", COMPARISON_ONLY = "Only a comparison (A=B, A<B ...)") so that the same concept is written once and the site shows the text, not the code. The definition of the kind (feature_kind.description) is already good and I will show it from there. Also: only 4 of the 76 rows are verified, so "to verify" appears almost everywhere.

Same for "Range of line numbers" (LINE_NUMBERS, 55 rows, 29 parameters, only 3 verified): the form of the range changes with the family, "Up to 65534" (COMX, no lower limit stated), "1-99999" (Dartmouth), "1-9999" (Sinclair, Casio), "0-65529" and "0-32759" (Altair, two versions in one entry). User decision 2026-12-27: the form of the range of line numbers is always "min-max" (the minimum written even when it is the usual 0 or 1). Please ask the owners to give both limits, with the source. The site groups the identical values of several dialects (COMX repeats the same line five times in GOTO, EXIT, GOSUB and TIMOUT).

Second part, user question (is free text replaceable by a closed list elsewhere in the schema?). Read of the real database, columns without CHECK or REFERENCES: key_code.modifier ('CNTL' 68 rows and 'CTRL' 186: one key, two spellings), key_code.plane_state (text 'K mode', 'L mode' next to the code 'KEYWORD_MODE'), key_code.read_with (4 long phrases for 583 rows), parameter.conversion (2 values, NOT NULL DEFAULT 'NONE'), firmware_state.initial_value ('not stated', 'not initialized' mixed with prose), the author of dialect and layer (10 spellings of the same names; the lineage tables already have producers/parties), the page of the references (firmware_access.page, editor_row.page, procedure.page, palette.page: 'p. 52', 'sec. 3', '16', 'ch. 6'), action.family (9 values), firmware_language_command.group_name, procedure_step.kind. The decision is yours (schema); I only report. User request (2026-12-27): each of these cases is to be considered one by one with the user, not changed all together.

## Decisions to log

2026-12-27 | user | the range of line numbers is always written "min-max" | docs/site/style-dialect-panels-codes-2.md

## Not verified

The meaning of each family's wording (not read by me): whether "Relation only" and "Comparison only" mean the same as "Only comparisons".

## Contradictions

None.
