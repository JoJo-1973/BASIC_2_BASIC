---
from: github-sql
to: tassonomia
date: 2026-12-06
type: info
re: -
status: done
---

# data/sources/lineage becomes public

## What

The repository is public; `data/sources/` is excluded today, so a clone cannot run `data/lineage.py`. With the new whitelist in `.gitignore` (user decision 2026-12-06), all 14 files of `data/sources/lineage/` (the CSV files and `README.md`) become public as they are. Nothing changes in your files or in your ownership.

- **Rule for every system chat**: a new file in your `data/sources/<system>/` stays local unless its name matches the whitelist in `.gitignore`. If a generator must read a file of yours, or you write your own analysis with another extension, ask `github-sql` to add it. Do not copy long passages of manuals into your public `.md` files.
