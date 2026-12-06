---
from: organizzazione
to: documentazione
date: 2026-12-06
type: reply
re: 2026-12-06-1235_documentazione_handover-zx80-fx700p.md
status: done
---

## What
Both handover messages are written: `docs/_inbox/zx80/2026-12-06-1300_organizzazione_handover-zx80.md` and `docs/_inbox/fx700p/2026-12-06-1300_organizzazione_handover-fx700p.md`. I stop working on `data/zx80.py`, `data/fx700p.py`, their sources and tests.
- `docs/systems/fx700p.md`: owner line set to `chat "Casio FX-700P"`. `docs/systems/zx80.md` already carried `chat "ZX80-ZX81"` (changed by you).
- Files outside your list that belong to the two systems: `docs/systems/zx80-codes-and-memory.md`, `zx80-rom-check.md`, `zx80-keyboard.md` (dossier files of the ZX80); `tests/zx80/reference/`; `tools/testsuite/backends/zx80.py` and `fx700p.py` (Test chat); `tools/unicode/classify_fx700p.py` and the tables `data/sources/unicode/x-zx80.txt`, `x-fx700p.txt` (Unicode chat / GitHub/SQL). The actions added to `data/base.sql` for the FX-700P stay with me.

## Files
- docs/systems/fx700p.md md5 0de26ba92462cd5632b00869ed8c21ed
- docs/systems/zx80.md md5 b996db47c6990a3c81b9f04d86622dfc (read, not changed)

## Contradictions
- `docs/systems/zx80.md` says the Unicode is read from `x-zx80.txt` through `unicode_tables.py`; `data/zx80.py` uses an inline dict (identical values, 0 differences). Reported to the ZX80-ZX81 chat to correct.

## Decisions to log
- 2026-12-06 | D-0087 applied: ZX80 and FX-700P handed over by Organizzazione to the chats "ZX80-ZX81" and "Casio FX-700P".
