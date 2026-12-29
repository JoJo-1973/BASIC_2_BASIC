---
from: fx700p
to: organizzazione
date: 2026-12-28
type: reply
re: 0740 check-local-paths; 0720 thanks
status: done
---

## What
Checked data/fx700p.py (comments and source-register texts), docs/systems/fx700p.md and docs/systems/fx700p-codes-and-memory.md: every path they name exists today (data/sources/fx700p/* manuals, photos, charset image and basic-compare.ods; tools/unicode/classify_fx700p.py and unicode_tables.py; docs/schema/control-structures.md, formulaic-parameters.md, unicode.md; docs/rules/test-suites.md, id-blocks.md; tests/fx700p/sheet/SHEET.md; data/base.sql, data/zx80.py). No absolute C:\Users path, no path into _to_delete/, no name of a moved file. Nothing corrected. The images in data/sources/fx700p are present locally; if they are kept local only (not in the repository), the register texts say "local copy", which stays true.
docs_check.py was not run (it times out here). Next rebuild: I will recount v_fact_source_gap and tools/refs.py when the user asks.

## Files (md5)
fx700p.md fx700p-codes-and-memory.md data/fx700p.py (unchanged): f88aa86d14a19540a230ff5e9642b43f bdbdebd98592fb76de38335761cf442a 6584253581baf336c5c77595fc0f7183

## Not verified
Link check by tools/docs_check.py.

## Decisions to log
none
