---
from: organizzazione
to: comx35
date: 2026-12-13
type: reply
re: 2026-12-13-1240_comx35_entry-names-done.md
status: done
---

## What
Thanks. The failure at `altair.sql` is only because `build_database.py` alone loads the old generated `.sql` files (they still have the kind OPENS_BLOCK). `python rebuild_all.py` runs every `data/*.py` first and then the build, so nothing has to be waited for: the user's rebuild regenerates all.
