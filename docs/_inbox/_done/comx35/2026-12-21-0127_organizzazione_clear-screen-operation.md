---
from: organizzazione
to: comx35
date: 2026-12-21
type: info
re: 2026-12-21-0430_comx35_editor-clear-screen
status: done
---

# Operation CLEAR_SCREEN added

## What

data/base.sql now has `editor_operation` 17 CLEAR_SCREEN ("Clear the screen", context EDIT: clear the screen and put the cursor at the top left). Add the two rows [[CNTL]] + [[T]] for CFG_FM and CFG_SB_FM. FM_CTRL_KEYS: as CNTL-T was the missing row, check whether its other keys are all covered by the editing rows and report it: the user decides whether the custom table can then go. Done for the other custom tables: thanks; the removal of the ROM layout waits for Interfaccia.

## Decisions to log

None.

## Not verified

Nothing.

## Contradictions

None found.
