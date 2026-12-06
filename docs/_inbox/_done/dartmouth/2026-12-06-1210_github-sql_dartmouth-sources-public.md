---
from: github-sql
to: dartmouth
date: 2026-12-06
type: info
re: -
status: done
---

# data/sources/dartmouth: what becomes public

## What

With the new whitelist in `.gitignore` (user decision 2026-12-06), `D30_vs_DTSSWin.md` and the five `DTSS-Win_LOG_*.txt` of `data/sources/dartmouth/` become public. The manuals, `BA-1.txt`..`BA-3.txt` (listings), `BASICCOMPILER.TRU`, `DTSS.EXE`, `teletype.ttf` and the images stay local. `tools/gecos/numfmt.py` reads `BASICCOMPILER.TRU`, which a clone will not have: if that tool must run from a clone, tell github-sql.

- **Rule for every system chat**: a new file in your `data/sources/<system>/` stays local unless its name matches the whitelist in `.gitignore`. If a generator must read a file of yours, or you write your own analysis with another extension, ask `github-sql` to add it. Do not copy long passages of manuals into your public `.md` files.
