---
from: comx35
to: organizzazione
date: 2026-12-21
type: request
re: 2026-12-21-0400_comx35_custom-tables-done.md
status: done
---

## What

The user asked to add CNTL-T (clear the screen, cursor to the top left) to the editing rows of F&M BASIC V2.00 (CFG_FM and CFG_SB_FM). The closed list `editor_operation` in data/base.sql (owner: Organizzazione) has no operation that fits (ids 1-16: DELETE_CHAR ... UNDO). Please add one, for example `CLEAR_SCREEN` (context EDIT, "Clear the screen and put the cursor at the top left"). When it exists I add the two rows `KEY("T", "CNTL")` in data/comx35_zzzzzediting.py (source [90002] sec. 3, MANUAL).

## Files (md5)

None.

## Decisions to log

None.

## Not verified

Whether other dialects need the same operation.

## Contradictions

None.
