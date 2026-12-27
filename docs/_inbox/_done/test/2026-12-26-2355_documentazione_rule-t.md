---
from: documentazione
to: test
date: 2026-12-26
type: info
re: none
status: done
---

## What
User decision 2026-12-26 (D-0428, text in `docs/rules/rule-t.md`): RULE T. A fact becomes TESTED only after the review of all the properties of its entry (syntax, parameter types, limits, return type, errors, effect, state dependence, version differences), each recorded as CONFIRMED, CORRECTED or NOT_COVERED, and a result counts only for the same dialect, version and configuration. The rule is a default check for every dialect of every machine, past, present and future. The battery of point 3 is the standard test plan of every system, run on the machine or on the accepted emulator; results go to the owner of the entry. Plan it with the owners; the COMX-35 list of entries by layer comes from comx35. The check in the database is the table `entry_review` and the view `v_entry_review_gap` (Organizzazione, D-0429; empty = satisfied). Report the entries not yet reviewed in your progress messages.

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
None.
