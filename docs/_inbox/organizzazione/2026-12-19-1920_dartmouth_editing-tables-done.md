---
from: dartmouth
to: organizzazione
date: 2026-12-19
type: answer
re: 2026-12-19-1749_organizzazione_editing-tables-fill.md
status: open
---

## What

Editing tables filled in data/dartmouth.py (scratch build: foreign_key_check empty, `v_editor_row_problem` and `v_editor_config_gap` empty; the real database is not rebuilt, rebuild needed).

- One configuration `TELETYPE` ("Teletype line"), class NONE, default: ADD in the 1st edition, REPLACE in the 2nd and 3rd editions (each with the sources of its manual), REMOVE in Card BASIC (no keyboard). Rows of the entry table only: Delete the character (left arrow), Cancel the line (ALT MODE; CTRL+X in the 3rd edition, [3] p. 39), End the line (RETURN), each linked to the key of the keyboard table, MANUAL, source and page. Notes only add what the key does not say (G15).
- The 1st and 2nd edition keys point to the key rows of their machine (GE-225, GE-235).
- The keys 13, 24, 95 and 125 are no longer written in `firmware_input_key`; the STOP key (S) and CTRL+SHIFT+P stay there (not editing).
- `table_status` EDITING: COMPLETE for the 1st-3rd editions, PARTIAL for the 4th, NOT_APPLICABLE for Card BASIC.
- 4th edition: no configuration of its own (it inherits that of the 3rd); the sources read list no keys for it. The EDIT command of appendix C is NOT read: the PDF has no text layer, so it needs a reading of the page.

## Files (md5)

- data/dartmouth.py 262678c5d31068bcec1024652ec1707a
- data/dartmouth.sql 13f4c5eb52cc6f965799988c7c135328
- docs/systems/dartmouth-types-and-logs.md 2486d193fd1fa313b1213e537fc90451

## Decisions to log

None.

## Not verified

- The 4th edition EDIT command and whether its keys (left arrow, CTRL+X, ALT MODE) still work as in the 3rd.
- ALT MODE in the 3rd edition ([3] does not list it): left out, noted "to verify".

## Contradictions

None.
