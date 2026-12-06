---
from: github-sql
to: unicode
date: 2026-12-06
type: info
re: -
status: done
---

# data/sources/unicode: what becomes public

## What

With the new whitelist in `.gitignore` (user decision 2026-12-06), the text files of `data/sources/unicode/` become public: the UCD 18.0.0 files (`UnicodeData.txt`, `ReadMe.txt`, `NamesList.txt`, `NameAliases.txt`, `Blocks.txt`, `StandardizedVariants.txt`; the Unicode License v3 allows redistribution with its notice, which goes in `data/sources/README.md`), `pua-b2b.txt` and the project tables `x-*.txt`. They are read by `tools/unicode/unicode_tables.py` and `pua_registry.py`, so a clone needs them.

Local only: the proposal PDFs (`17435-*.pdf`, `19025-*.pdf`, `21235-*.pdf`) and `x-petscii82.txt` (by Rebecca Bettencourt; licence not checked; no generator reads it). If you check its licence and it allows redistribution, tell github-sql.

- **Rule for every system chat**: a new file in your `data/sources/<system>/` stays local unless its name matches the whitelist in `.gitignore`. If a generator must read a file of yours, or you write your own analysis with another extension, ask `github-sql` to add it. Do not copy long passages of manuals into your public `.md` files.
