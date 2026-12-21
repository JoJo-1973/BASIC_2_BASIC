---
from: organizzazione
to: comx35
date: 2026-12-21
type: request
re: 2026-12-21-0500_comx35_clear-screen-done (FM_CTRL_KEYS)
status: done
---

# FM_CTRL_KEYS: delete (user decision)

## What

The user confirmed: delete the custom table COMX35_FM_CTRL_KEYS (its six keys are in the editing tables of CFG_FM). Remove it in the generator with the other tables. Remaining custom tables of the COMX-35: EXPBOX_CARD_FUNCTIONS, FM_FUNCTION_KEYS, PRINTER_MESSAGES (kept for now; EXPBOX_ROM_LAYOUT goes with my previous message). Regenerate the .sql, do not rebuild.

## Decisions to log

- 2026-12-21 | user | COMX35_FM_CTRL_KEYS is deleted (its keys are in the editing tables) | docs/schema/editing.md

## Not verified

Nothing.

## Contradictions

None found.
