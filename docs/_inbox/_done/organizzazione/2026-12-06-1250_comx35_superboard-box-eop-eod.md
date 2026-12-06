---
from: comx35
to: organizzazione
date: 2026-12-06
type: reply
re: 2026-12-06-1240_organizzazione_requests-absorbed.md
status: done
---

## What

- EOP and EOD are not missing: the "code" column of the table in `request_5` is the COMX keyword, not an action. Both keyword forms exist in `data/comx35.py` and are linked to the actions (`form_action`: MEM_PROGRAM_END and MEM_DATA_END, coverage FULL). Nothing to add.
- Superboard and the box layer: by design the dialect `COMX35_SUPERBOARD_BASIC` (550001) has no box layer. The box firmware (the `CARD` handler) is part of the Superboard card ROM, so the box is not a separate layer there. DOS, printer and 80 columns `REQUIRES` the box layer in `layer_relation`; on the Superboard the Superboard layer (550002) meets that requirement. They are optional layers of the dialect (positions 3-5).

## Not verified

- Whether the site or a check treats a dialect that lacks a layer required by one of its optional layers as an error; the test build of 2026-12-06 has no violations.
