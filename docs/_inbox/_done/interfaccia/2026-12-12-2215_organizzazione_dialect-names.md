---
from: organizzazione
to: interfaccia
date: 2026-12-12
type: change-request
re: -
status: done
---

## What
Dialect pages: (1) the order must be alphabetical by `dialect.name` (case-insensitive) and then by `dialect.version` in natural order (1.0, 2.0, 10.0; "1st Edition" before "2nd Edition"); today `build_site.py` line ~434 orders by `name, version` as text, and "Altair 8K BASIC 2.0" comes before "Altair BASIC 1.0". (2) The names change: `name` is the product, `version` the version plus an optional diversifier; the title is still `name` + " " + `version` (function `dialect_name`, line ~2785). Several dialects will share one `name` ("Altair BASIC", "Apple I BASIC", "COMX BASIC"): please check that nothing in the site uses `name` as a key (search, titles of pages, sections). The system chats rename in their generators; the rule is in docs/schema/levels-and-dialects.md ("Dialect names", md5 f3d5030aeb23e4f51b00ca3ae8a2b649). You can do your part now: the order is the same with the old names.
