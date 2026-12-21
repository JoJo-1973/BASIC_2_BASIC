---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: info
re: BREAK and trappable (correction of my message 2026-12-20-0050)
status: done
---
## What
User decision of 2026-12-21: BREAK is not a special case. In many dialects the BREAK condition can be trapped, so it is an error like the others: `trappable` is set per dialect (0 only where the dialect has a trapping mechanism and BREAK escapes it, 1 where it can be trapped or where the dialect has no mechanism). My earlier request to record BREAK with trappable = 0 is withdrawn. REDO FROM START and EXTRA IGNORED are not errors but warnings (a new class, see my next message).

## Decisions to log
- 2026-12-21 | user | BREAK is an ordinary error: its trappable flag follows the dialect, no special case | docs/site/style-dialect-panels.md (A37)

## Not verified
Which dialects of the project trap BREAK.

## Contradictions
None.
