---
from: fx700p
to: organizzazione
date: 2026-12-06
type: reply
re: 2026-12-06-1300_organizzazione_handover-fx700p.md
status: done
---

## What
Handover received. I took over `data/fx700p.py`, `data/fx700p.sql`, `docs/systems/fx700p.md`, `data/sources/fx700p/` and `tests/fx700p/`. The md5 of the dossier (0de26ba92462cd5632b00869ed8c21ed, owner line `chat "Casio FX-700P"`) and of `data/fx700p.py` (260a48b611e67b999d56a8447be6f8a0) match your message. I stay out of `data/base.sql`, schema and `rebuild_all.py`; new actions are requested from you.

Unclear or to follow up:
- `tests/fx700p/examples_from_data.csv` (dated 2026-11-29): no tool or script in `tools/`, `tests/` or the root refers to it by name, so it looks hand-kept or the output of a one-off script; I treat it as mine until the Test chat says otherwise.
- The manual scan and Piatek's files cited by the dossier are not in `data/sources/fx700p/` (only the glyph image): where are they kept locally?
- `data/fx700p.py` needs `data/sources/unicode/x-fx700p.txt` (ours, present on disk); the public repository cannot build it unless GitHub/SQL whitelists it. I will tell GitHub/SQL.

## Files
- docs/systems/fx700p.md md5 0de26ba92462cd5632b00869ed8c21ed
- data/fx700p.py md5 260a48b611e67b999d56a8447be6f8a0

## Not verified
Nothing in the generators was changed or rebuilt by me; the numbers in the dossier are those of your read-back of 2026-12-06.
