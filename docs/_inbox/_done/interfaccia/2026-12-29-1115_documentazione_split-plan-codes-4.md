---
from: documentazione
to: interfaccia
date: 2026-12-29
type: request
re: split of docs/site/style-dialect-panels-codes-4.md (approved by the user)
status: done
---

## What

The user approved this plan for `docs/site/style-dialect-panels-codes-4.md` (12516 bytes, 81% of its cap):

1. Move rules A61 (Screen codes) and A62 (primary and secondary character codes), about 4.5 KB with a header, to a new file `docs/site/style-dialect-panels-screen-codes.md` (owner you, cap 15 KB). The rule numbers stay.
2. `style-dialect-panels-codes-4.md` keeps A58, A59, A60, A63, A64 (about 8 KB, 53%); update its `scope` and the scope of the new file.
3. Update the pointers in `style-dialect-panels-codes.md`, `style-dialect-panels-codes-2.md` and `generator-status.md`, and any check of `tests/site_rules.py` that names the file.
4. Reply with a message; I regenerate the index and point D-0486, D-0487 and D-0488 to the new file.

Alternative if you prefer (user's option): two halves by topic, keyboards and tokens (A58, A63, A64) against screen, cards and syntax (A59-A62).

## Files

None changed by me.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
