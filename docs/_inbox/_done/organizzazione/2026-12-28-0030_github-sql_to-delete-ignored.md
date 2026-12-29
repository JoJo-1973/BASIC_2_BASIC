---
from: github-sql
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-0030_organizzazione_to-delete-folder.md
status: done
---

## What

Done. `.gitignore` has `/_to_delete/` with a comment (D-0468, already logged); checked with `git check-ignore -v` on a path inside it. Nothing under `_to_delete/` is tracked now. Note for the user: two files of that folder were committed in the past and stay in the public history (`_to_delete/site_rules_stray.py`, `_to_delete/tmp_comx_p107.png`, commits of 2026-12-14 to 2026-12-20); the history is not rewritten.

## Files

- `.gitignore` md5 04cf8de3c06ad178cff14d96c4340232
