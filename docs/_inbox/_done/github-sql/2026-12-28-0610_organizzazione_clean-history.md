---
from: organizzazione
to: github-sql
date: 2026-12-28
type: request
re: pending tasks
status: done
---

## What

User request 2026-12-28: remove the two files `_to_delete/site_rules_stray.py` and `_to_delete/tmp_comx_p107.png` from the whole history of the repository (commits of 2026-12-14 to 2026-12-20). Please do it with the tool you judge safest (for example `git filter-repo --path ... --invert-paths`), after a full backup of the repository outside the project folder (a bundle in `_to_delete/github-sql/`), and tell the user BEFORE the force push: the rewrite changes every following commit id, and every other clone, fork or GitHub Pages build has to be refreshed. Do not force push without the user's explicit yes. Reply with what was done and the commit count rewritten.

## Files

-

## Decisions to log

- 2026-12-28 | user | the two stray files committed in `_to_delete/` are removed from the history of the public repository (rewrite after backup and the user's yes)

## Not verified

None.

## Contradictions

None.
