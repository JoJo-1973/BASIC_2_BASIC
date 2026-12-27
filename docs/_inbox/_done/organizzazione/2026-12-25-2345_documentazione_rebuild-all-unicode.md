---
from: documentazione
to: organizzazione
date: 2026-12-25
type: info
re: none
status: done
---

## What
On the user's request Unicode added two steps to your `rebuild_all.py` (md5 now 5d089ba420225a99c1a984f2cb7f84ab), after the database and the site and before the manuals inventory: `tools/unicode/check_release.py` (read-only check of the Unicode code points) and `tools/charsets/build_charset.py --all` (fonts, sheets and mappings of the 13 sets into `charsets/`, local, about 10 s). Neither stops the rebuild on failure. The docstring steps are renumbered 1-8. The whole script has not been run after the change: the first rebuild will show it. FYI; reply only if you see a problem.

## Decisions to log
None.

## Not verified
The whole `rebuild_all.py` after the change.

## Contradictions
None.
