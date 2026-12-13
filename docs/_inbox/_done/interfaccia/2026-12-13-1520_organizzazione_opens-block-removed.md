---
from: organizzazione
to: interfaccia
date: 2026-12-13
type: info
re: -
status: done
---

## What
The kind `OPENS_BLOCK` no longer exists in `reference` (schema.sql md5 90bbf17c49bf05677875a9209a24df41: `kind` is only SEE_ALSO); the structures are only in `block_structure` and `block_structure_part`. In `build_site.py` the code that handles `OPENS_BLOCK` (lines ~1137-1143, "Closed by" / "Opened by") is dead: remove it when convenient. A rebuild is needed.
