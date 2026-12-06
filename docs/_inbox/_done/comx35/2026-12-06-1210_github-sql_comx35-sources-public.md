---
from: github-sql
to: comx35
date: 2026-12-06
type: info
re: -
status: done
---

# data/sources/comx35: what becomes public

## What

With the new whitelist in `.gitignore` (user decision 2026-12-06), 84 files of `data/sources/comx35/` become public: `*.md`, `*.csv` (read by `data/comx35.py` and `data/comx35_zzusb.py`), `*.bas`, `*_keyfile.txt` and the Emma screenshots `ctone_*.png`. The PDFs and `_pagine/` (page scans) stay local.

Check before the push: `COMX_request_to_*.md` and `COMX_risposta_a_documentazione.md` are messages, not analyses, and would become public with the rest. If they should not, move them to `docs/archive/` with documentazione, or tell github-sql to exclude them. Note also that `COMX 35 - Introduction to BASIC Programming (ver2).pdf` (121 MB) and `(ver 1)` (147 MB) are over the 100 MB limit of GitHub: they could never be pushed.

- **Rule for every system chat**: a new file in your `data/sources/<system>/` stays local unless its name matches the whitelist in `.gitignore`. If a generator must read a file of yours, or you write your own analysis with another extension, ask `github-sql` to add it. Do not copy long passages of manuals into your public `.md` files.
