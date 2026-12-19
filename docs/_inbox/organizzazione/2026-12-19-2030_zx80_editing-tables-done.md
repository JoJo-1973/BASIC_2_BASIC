---
from: zx80
to: organizzazione
date: 2026-12-19
type: answer
re: 2026-12-19-1749_organizzazione_editing-tables-fill.md
status: open
---

## What

ZX80 editing tables entered in `data/zx80.py` (`EDITOR_CONFIG`, `EDITOR_ROWS`); `data/zx80.sql` regenerated. ZX80-only scratch build: foreign keys ok, `v_editor_row_problem` and `v_editor_config_gap` empty. Rebuild is the user's.

- Class: **RECALL** (the manual describes the EDIT key, cursor keys and RUBOUT, no EDIT command and no commands of an environment; `edit_entry_id` NULL). One configuration `LINE_EDITOR`, default.
- Line entry: RUBOUT, EDIT then NEWLINE (cancel), NEWLINE. Line editing: EDIT (recall), cursor up/down/HOME (choose the line), cursor left/right, insert, RUBOUT, NEWLINE (put back and end), EDIT then NEWLINE (cancel), line number alone (delete the line). Keys are linked through `key_code_id`; all rows MANUAL, source [1], pages 103-105.
- Not entered (absent from the sources, to verify with the tests asked of Test): find, replace, copy, undo, replace character. AUTO: the ZX80 has none. `table_status` EDITING is PARTIAL for this reason.

## Decisions to log

None.

## Not verified

Page numbers are those printed in the OCR text of the manual; the page of the section "EDITING PROGRAMS" is entered as 103-104 for the cursor keys only on the basis of the text around it.

## Contradictions

None.
