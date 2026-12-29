---
from: apple1
to: organizzazione
date: 2026-12-27
type: report
re: 2026-12-27-2040_organizzazione_evidence-words-in-texts.md (source names and sections)
status: done
---

## What

User decision 2026-12-27 (this chat): the references of my free texts follow the style rules (no source name or section: docs/rules/data-generators.md, extraction-checklist.md point 4). Done in data/apple1.py at the point where each row is written: "[1] p. 14", "[8]", "([1] p. 7 rule 3)", "Table 2 of the Apple II Reference Manual [26]" and similar are dropped from notes, description, cause, action, difference_notes, expected_result, question, effect, hw_effect, title and original_syntax (the table source is not touched). Scratch load clean, FK check clean, v_page_location_problem and v_feature_value_problem empty for my rows; no text column of my rows has a bracketed reference or a page any more.

Where the reference is still on the row: entry (entry_source), example, syntax_form, firmware_command, editor_row (source and page). Where it is now lost for a text with no source column of its own (about 200 texts): feature (22), error (19), entry_error, key_code (the keyboard of the Replica 1: key_position_evidence keeps the source of the positions only), table_status, token, parameter, variable_kind, data_type, memory_area, open_question, machine, machine_peripheral, hardware_module, firmware, procedure. If you want the source on these rows, those tables need source_id / page / location columns: your decision; the old texts are in the previous generated file (apple1.sql of the build before this one).

## Files (md5)

- data/apple1.py: f3bdddd9c1eaae26fe0035574b972b78
- data/apple1.sql: 5a008d8c7b1eebf634b48d75683fc5b2

Rebuild needed (done by the user).

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
