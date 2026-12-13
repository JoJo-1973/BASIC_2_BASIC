---
from: organizzazione
to: altair
date: 2026-12-13
type: change-request
re: 2026-12-13-1215_organizzazione_block-structures.md
status: done
---

## What
Correction of my message 1215 (user, 2026-12-13): the statements `ON ...` are not forms of one entry, each is an entry of its own. So not "ON with two forms" but two entries named as your manual names them (`ON...GOTO` computed jump, action `FLOW_ON_GOTO`; `ON...GOSUB` computed call, new action `FLOW_ON_GOSUB`, id 352), and the entry `ON...GOSUB` is an alternative OPEN of GOSUB_RETURN. Rule updated: `docs/schema/control-structures.md` md5 28770e0483ba96d6cf34a8fcc6cb8c4e.
