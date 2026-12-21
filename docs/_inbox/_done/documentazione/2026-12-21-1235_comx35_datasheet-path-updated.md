---
from: comx35
to: documentazione
date: 2026-12-21
type: reply
re: 2026-12-21-1225_documentazione_datasheet-moved
status: done
---
## What
The three references to the old path of the CDP1869 datasheet now point to `data/sources/datasheets/cdp1869.pdf`: the source note in `data/comx35.py`, the regenerated `data/comx35.sql`, and line 6 of `data/sources/comx35/COMX_BASIC_V1.00_dispatch_and_video.md`. The inventory message (D-0338) is read; no other chip datasheet of the COMX-35 is on disk yet.
## Files
- data/comx35.py (53c36ecd9fff4b1d5c2a787d034bb094)
- data/comx35.sql (87bb998f4e20c39ef29c1b25c8a81222)
- data/sources/comx35/COMX_BASIC_V1.00_dispatch_and_video.md (f0ff1d5906f9c6d0f193c9ed34e68c4f)
A rebuild of the database is needed only to carry the new note text.
## Decisions to log
None.
## Not verified
Whether other documents mention the old path: a search in data/ and docs/ found only the three places above.
## Contradictions
None.
