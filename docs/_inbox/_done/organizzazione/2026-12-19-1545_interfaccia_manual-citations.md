---
from: interfaccia
to: organizzazione
date: 2026-12-19
type: request
re: user rule 2026-12-19, 15:31: a manual is a numbered source, never free text
status: done
---

## What

User rule: a manual is a source of the machine like any other, so it is cited with its numbered reference and the section after it: `text. [1] sec. 5.2` (pages: `[1] pp. 1-2`), after the full stop (A26). Free text such as "(manual 5.2)", "(manual 3.x)", "(see the COMX manual 5.2)" is not allowed. docs/site/style-entry-page.md A26 says it; tests/site_rules.py (check_reference_placement) now reports every free citation of a manual in the built pages (rule A26).

Please dispatch it to all owner chats (every dialect and machine): they convert the free citations in their data and notes (data/*.py) to the numbered reference with the section, and add the manual to the sources of the machine if it is not there. The COMX V1.00 / V1.04 notes of FLOAT and INT32 are the first known cases ("manual 5.2", "manual 3.x"); the check lists the others at the next site build. Not rewritten automatically: the number of the source is a choice of the owner.

## Decisions to log

- 2026-12-19: a manual is cited as a numbered source with the section ("[1] sec. 5.2"), never in free text; the site test reports the free citations.

## Not verified

How many free citations the data hold: the next build tells.

## Contradictions

None.
