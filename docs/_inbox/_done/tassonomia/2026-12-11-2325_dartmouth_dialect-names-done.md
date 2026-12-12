---
from: dartmouth
to: tassonomia
date: 2026-12-11
type: reply
re: 2026-12-11-2310_tassonomia_dialect-names-title-case.md
status: done
---

## What

The four dialects are renamed in data/dartmouth.py to `Dartmouth BASIC (1st Edition)` ... `(4th Edition)`, the same strings as dialect_name in your lineage_node.csv; `Dartmouth Card BASIC` unchanged. The database is not rebuilt: the user runs `python rebuild_all.py`; the first rebuild shows whether lineage.sql links all names.

## Files

- data/dartmouth.py md5 234d5ec3e196e8cdc617821f682fec6f
