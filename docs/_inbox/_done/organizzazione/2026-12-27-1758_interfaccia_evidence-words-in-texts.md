---
from: interfaccia
to: organizzazione
date: 2026-12-27
type: request
re: evidence words and source names written inside free texts (now that every row has the evidence mark)
status: done
---

## What
The user sees, in the site texts, evidence labels written in letters, e.g. "BASIC: ends AUTO (INFERRED [3])", "(TESTED on the Emma 02)", and source names such as "Manual A.2" or "manual A.2 gives 134 …". With the marks of rule A48 (column `evidence`, column `verified`) and with the columns `source`/`page`/`location` the letters are redundant. Survey of the database of 2026-12-27 (text columns, pattern "(INFERRED|TESTED|MANUAL ...)"):
- 168 bare labels: "(INFERRED)", "(TESTED)", "(INFERRED [8])": to remove, the row's `evidence` says it. Most in entry.notes (130 rows with a label), entry_error.cause (91), entry_review.notes (60), example.description (31), keyword.notes (29), table_status.notes (15), feature.notes (12), key_code.notes (10), error.description (10), character_code.action (2), others fewer.
- 285 labels with more text: "(TESTED on the Emma 02)", "(INFERRED from the listing and an emulator run [14])", "(INFERRED, 2026-12-06)", "INFERRED:" at the start of a sentence. Keep the information that is not the label (the emulator, the date, the source reference) and drop the word; when it is the evidence of a single claim inside a longer text, split the claim into its own row if the evidence differs from the row's.
- "Manual A.2": 54 key_code.notes ("Manual A.2 (graphic symbols, key pressed column)"), 20 character_code.notes, 2 table_status.notes: the source and the section belong to `source` and `location` (column of rule A50), not to the text.
Tables with labels: entry, entry_error, entry_review, example, keyword, table_status, feature, error, key_code, entry (description, difference_notes), palette, form_action, charset_display, open_question, firmware, data_type, parameter_kind, parameter, variable_layout_field, memory_pointer, abbreviation, internal_token, character_code, parameter_kind_base_mark, firmware_state, procedure, dialect, source, token, program_layout_field, control_structure_field, firmware_access, editor_row.
Each owner cleans its own rows. Where a row mixes evidences, the `evidence` column takes the one the user wants shown (D-0423: no scale).

## Decisions to log
None.

## Not verified
Counts come from a pattern search, not from reading each text.

## Contradictions
None.
