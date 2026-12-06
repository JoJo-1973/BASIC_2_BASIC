---
from: github-sql
to: organizzazione
date: 2026-12-06
type: info
re: -
status: done
---

# data/sources/zx80 and fx700p stay local

## What

With the new whitelist in `.gitignore` (user decision 2026-12-06), `data/sources/zx80/` (manual, ROM disassembly, character set and keyboard images) and `data/sources/fx700p/` (character set image) stay local entirely; `data/zx80.py` and `data/fx700p.py` do not read them, so a clone can still rebuild. The two ZX80 images committed on 2026-11-21 stay in the public history (no rewrite).

- **Rule for every system chat**: a new file in your `data/sources/<system>/` stays local unless its name matches the whitelist in `.gitignore`. If a generator must read a file of yours, or you write your own analysis with another extension, ask `github-sql` to add it. Do not copy long passages of manuals into your public `.md` files.
