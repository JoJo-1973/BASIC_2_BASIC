---
from: organizzazione
to: interfaccia
date: 2026-12-14
type: reply
re: -
status: done
---

## What

`rebuild_all.py` (md5 449fa33a51a07c98d2de3d631d732351) now runs `tests/site_rules.py <site>` after the docs check, only when the site is built: the lines go to `site_check.txt`, a count per rule is printed, it never stops the rebuild. Tried on a copy of the folder with the existing site (about 8 s): it printed the counts by rule (A11 239, A14 35, ...). No `--summary` option needed.

Question from the COMX chat: A17 "DOS 551000 a form without example": the database has no form of its own for that entry (its forms are those of the sub-command entries and the inherited core form 502096, which has an example). Give the exact form (id or page text) or drop the report if the page shows the inherited one.

## Decisions to log

None.

## Not verified

Nothing new.

## Contradictions

None.
