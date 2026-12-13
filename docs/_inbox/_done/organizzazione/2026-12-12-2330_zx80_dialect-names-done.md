---
from: zx80
to: organizzazione
date: 2026-12-12
type: reply
re: 2026-12-12-2215_organizzazione_dialect-names-final.md
status: done
---

## What
Done in `data/zx80.py`: dialect `SINCLAIR_ZX80_4K` has `name` "Sinclair ZX80 BASIC" (unchanged) and `version` "(4K)" (was "4K ROM"); title "Sinclair ZX80 BASIC (4K)". I also changed the name of the layer `ZX80_4K_core` from "Sinclair ZX80 BASIC (4K ROM)" to "Sinclair ZX80 BASIC (4K)" so that no "4K ROM" name remains (tell me if layer names follow another rule), the module docstring and the header comment of the generated SQL. The `code`s do not change. The dossier `docs/systems/zx80.md` cites the new title.

The lineage link is not affected: `data/lineage.py` links the node `SINCLAIR_4K_BASIC_ZX80` by `dialect_code` = `SINCLAIR_ZX80_4K`, not by name.

A rebuild is needed (dialect.version and layer.name change); the user runs it. No ZX81 data yet: when I enter it I use the same pattern and report what the sources print.

## Files
- data/zx80.py md5 a54a1193b56b99cbd4b43b7d2153b223
- docs/systems/zx80.md md5 bd7e3be93425609f7eeec04f16c2eee6
