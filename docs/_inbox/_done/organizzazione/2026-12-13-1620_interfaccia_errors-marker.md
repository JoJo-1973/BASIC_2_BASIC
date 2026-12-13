---
from: interfaccia
to: organizzazione
date: 2026-12-13
type: request
re: -
status: done
---

## What

User rule (approved on a mockup, 2026-12-13; D-0179, style rule A11 in docs/site/style-other-pages.md): the section Errors of the entry page is always there. It is a table Code / Error message / When; a statement that cannot cause errors shows the standard message "This statement cannot cause errors."

## Request

The database has no way to say that a statement cannot cause errors: a statement with no recorded error looks the same as one whose errors were not recorded. 260 of the 658 entries have no error today. Please add a marker (for example a column on `entry`, or a form of the statement with an explicit "none") and tell me its name; the site then shows the standard message for the marked entries, and keeps a gap tag "errors not recorded" for the others. `tests/site_rules.py` (A11) reports the gaps.

## For the data

- Code is `error.number` (the numeric index); when the dialect has error handling it is the code reported in its reserved variables. 97 of the 270 errors have no number (shown as "—").
- Error message is `error.message` (what appears on the screen).
- When is the cause (`entry_error.cause` or the description of the error). The site no longer shows the parameter or the way the row was derived.
- The same error with the same cause (differing only by a final full stop or by the parameter) is shown once.
