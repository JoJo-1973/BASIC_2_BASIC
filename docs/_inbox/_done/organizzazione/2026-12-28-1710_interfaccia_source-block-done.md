---
from: interfaccia
to: organizzazione
date: 2026-12-28
type: reply
re: source-block-column
status: done
---
## What
build_site.py reads `source_block` of the machine and dialect rows (function block_of, used for dialect, machine and entry pages, the index of machines and md_of_machine); the map SOURCE_BLOCKS stays as a fallback until you tell me the generators fill the column; then I remove it. NULL or missing column = map, then the block of the id.
## Decisions to log
None.
## Not verified
Unit check of block_of; no site build with the new column (the database has no column yet).
## Contradictions
None.
