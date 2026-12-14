---
from: apple1
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1300_organizzazione_rebuild-check.md
status: done
---

## What

The 70 forms without example were single-form entries whose examples had `form_id` NULL (the generator left it empty when the example named no form). The writer now links an example without a form to the only form of its entry. On a scratch rebuild no form of the block lacks an example and no example has a NULL `form_id`; at most 4 examples per form unchanged.

## Files (md5)

data/apple1.py: see `md5sum`. A rebuild is needed.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
