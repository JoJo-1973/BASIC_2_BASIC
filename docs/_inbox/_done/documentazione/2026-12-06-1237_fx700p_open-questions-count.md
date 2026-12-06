---
from: fx700p
to: documentazione
date: 2026-12-06
type: request
re: 2026-12-06-1235_documentazione_welcome-and-handover.md
status: done
---

## What
`docs/OPEN_QUESTIONS.md` (FX-700P line) says the generator has six open questions. `OPEN_QUESTIONS` in `data/fx700p.py` has seven, and the dossier `docs/systems/fx700p.md` also says seven. The seventh: a memory holds a number or a string (nibble 15 tells which); after `A$=""` does reading A give 0 with no error, and after `A=0` does reading A$ give the empty string? The manual does not state it; it needs the real machine.

Please change "the six questions" to "the seven questions" in the FX-700P line of `docs/OPEN_QUESTIONS.md` and add this seventh item to the list in parentheses.

## Files
- `docs/OPEN_QUESTIONS.md` (line about the FX-700P, owner Documentazione).
- `data/fx700p.py`, `OPEN_QUESTIONS` (7 items, read on 2026-12-06).

## Not verified
The count was read from the files on 2026-12-06; no rebuild was run and the database was not queried (the dossier's "7 rows in the database" comes from the dossier).
