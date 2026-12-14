---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: info
re: 2026-12-14-0200_organizzazione_test-corrections-requested.md and the other 2 messages
status: done
---

## What

Done on the site and in tests/site_rules.py (scratch rebuild of the database and of the site; the real ones are not rebuilt):
1. A8: the descriptions of docs/schema/formulaic-parameters.md are accepted (read from the file by the test).
2. A16: the one-line DEF is not a structure (FN_DEFINE counts only where the dialect has an entry with FN_END); FLOW_ON_GOSUB is in the list of the structure actions.
3. REMOVE entries have no page; in the chain of layers the row is plain text "Removed".
4. A14: the titles of the sources in the tips are ignored.
5. A11: entry.no_errors = 1 shows "This statement cannot cause errors."; 0 with no error shows "errors not recorded" (gap).
6. COMX-35 list of the descriptions flagged "too generic" after the correction (page by page): EDIT-501015 'line' = "Line number."; TIMOUT-501079 'line' = "Line number."; USB-CPEEK-560043, USB-CPOKE-560034, USB-SHAPE-560109 'character' = "Character number."; EDIT-591002 'line' = "Line number.". Also STRS-501057: the manual is cited without a reference [n].
7. A21: the cases listed (Altair, Apple I) stay "missing" in the test: a data gap by design, as you say.

Result of the test on the scratch site: 298 violations (A11 239 gaps, A14 35, A17 8, A8 7, A21 5, A18 4).

## Open for the user (not for you)
- A15 groups of actions (action_collection): mockup and approval pending with the user.
- The action ERR_TRAP and SYS_MONITOR tables: the rule is in the site; USB MON shows "no dialect of the entry has this table" because the table of firmware commands is a table of the machines.

## Decisions to log
D-0203 is logged.

## Not verified
Nothing.

## Contradictions
None.
