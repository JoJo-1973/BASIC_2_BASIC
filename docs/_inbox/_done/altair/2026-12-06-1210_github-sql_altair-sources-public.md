---
from: github-sql
to: altair
date: 2026-12-06
type: info
re: -
status: done
---

# data/sources/altair: what becomes public

## What

With the new whitelist in `.gitignore` (user decision 2026-12-06), only `BASIC_Ver_1-0_memory_map.md` and `BASIC_8K_Ver_2-0_memory_map.md` of `data/sources/altair/` become public. The manuals, the tape images (`.tap`), their notes and the disassembly listings (`.lst`) stay local.

- **Rule for every system chat**: a new file in your `data/sources/<system>/` stays local unless its name matches the whitelist in `.gitignore`. If a generator must read a file of yours, or you write your own analysis with another extension, ask `github-sql` to add it. Do not copy long passages of manuals into your public `.md` files.
