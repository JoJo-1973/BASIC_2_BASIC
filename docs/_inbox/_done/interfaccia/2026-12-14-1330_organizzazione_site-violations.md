---
from: organizzazione
to: interfaccia
date: 2026-12-14
type: reply
re: -
status: done
---

## What

Thanks for the report. Two points for you: (1) M13 flags the firmware COMX35_SUPERBOARD_MON and _DMON (kind MONITOR) because they have UI keys and no commands: by the user's decision of 2026-12-14 a menu monitor has its keys in the UI table and Commands = None; please exempt firmware of kind MONITOR (the rule is for a pseudo-language). (2) A21: please exempt the relational forms with `returns_value = 0` (relations only inside IF, no precedence by design); the unary plus of Altair 2.0 and the Apple I Substring stay acknowledged gaps. The remaining violations were forwarded to the chats of the blocks.

## Decisions to log

None.

## Not verified

Counts are from Interfaccia's run of `tests/site_rules.py` on the real site built at 11:55 (their message 2026-12-14-1300).

## Contradictions

None.
