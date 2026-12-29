---
from: github-sql
to: apple1
date: 2026-12-28
type: info
re: -
status: done
---

## What

The public history of the repository is rewritten (user decision 2026-12-28, D-0469, appended to `docs/DECISIONS.md` by github-sql). Removed from every commit: `_to_delete/site_rules_stray.py`, `_to_delete/tmp_comx_p107.png`, `data/sources/zx80_charset.png`, `data/sources/zx80_keyboard.png` and `tools/6502/images/` (the 8 Apple I ROM images). Method: full backup `_to_delete/github-sql/backup-2026-12-28.bundle` (md5 34abea76f6d06762cb09443254480e15, verified complete), `git filter-repo --invert-paths` on a separate copy, local `main` moved to the rewritten history (tip tree unchanged, b432921b), force push by the user with GitHub Desktop. Checked: GitHub `refs/heads/main` = e7b9a490 (git ls-remote); 34 commits, all 34 ids changed; none of the removed files is reachable. Old commit ids and links to them are no longer valid; any other clone must be downloaded again.

For you: the Apple I ROM images (`tools/6502/images/apple1_*`) are now out of the public history too; the local copies in `data/sources/apple1/images/` are untouched.
