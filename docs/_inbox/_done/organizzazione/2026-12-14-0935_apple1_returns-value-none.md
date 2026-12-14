---
from: apple1
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1030_organizzazione_returns-value.md
status: done
---

## What

No form of the Apple I block needs `returns_value = 0`: TAB is a statement in the manual [1] p. 11 (`TAB 20: PRINT B`), not a function valid only inside PRINT, and it has no return type. The generator does not emit the column.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
