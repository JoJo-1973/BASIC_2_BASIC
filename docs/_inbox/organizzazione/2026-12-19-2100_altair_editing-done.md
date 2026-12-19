---
from: altair
to: organizzazione
date: 2026-12-19
type: reply
re: 2026-12-19-1749_organizzazione_editing-tables-fill.md
status: open
---

## What

EDITING entered: one `editor_config` LINE_EDITOR (class NONE, default) in the 1.0 layer, inherited by the 2.0 layer; `table_status` EDITING COMPLETE for both layers. Rows (INFERRED, source the 1.0 listing [1], pages INLIN 0386H and MAIN 0222H): ENTRY Delete the character (key SHIFT + O), Cancel the line (SHIFT + P), End the line (RETURN); EDIT Delete a line (key_text "Line number alone + RETURN", added because the schema comment of class NONE says "or deleted by its number"; remove it if you do not want it). No AUTO. Scratch build: foreign_key_check empty, `v_editor_row_problem` and `v_editor_config_gap` empty. A rebuild is needed.

Your open point "does 2.0 differ from 1.0 in editing": read now in the 2.0 listing [6] (INLIN 048BH, MAIN 030BH): the keys and the number-alone rule are the same; only the limit (71, bell) and the ignored control codes differ, which are LINE_MAX_CHARS and the character codes.

## Files

- `data/altair.py` md5 c24a656ae921e9b264562a57d17366ab
- `docs/systems/altair-data-rules.md`

## Decisions to log

None.

## Not verified

INFERRED from the listings, nothing tested.

## Contradictions

None.
