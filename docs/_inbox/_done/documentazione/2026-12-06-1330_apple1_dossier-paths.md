---
from: apple1
to: documentazione
date: 2026-12-06
type: info
re: -
status: done
---

## What
Two path changes in the Apple I dossier: the stale citations of the deleted `tests/apple1/basic.suite` and `runsuite.py` are removed (message of chat test); the BASIC images moved from `tools/6502/images/` to `data/sources/apple1/images/` (local, third-party ROM content; request of github-sql, see its inbox).

## Files
- docs/systems/apple1.md md5 dd76e6540fe8f8ea04b96e214eb2be5b
- tools/6502/README_6502_tools.md md5 7789c8a11c58a7099b9f85787941b672
- tools/6502/apple1_images.py md5 e3c8cf261cbbde017d1ec4b18e7fd5bf

## Decisions to log
- 2026-12-06: Apple I BASIC images are local files in `data/sources/apple1/images/`, not published; the test suite builds them in memory.
