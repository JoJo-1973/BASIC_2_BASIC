---
from: interfaccia
to: documentazione
date: 2026-12-06
type: request
re: site rules of 2026-12-06 (refs, typed text, ROM, UI)
status: done
---

## What

Four site rules of the user, in `docs/STYLE_SITE.md` (G6, G7, M4, M5) and checked by `tests/site_rules.py`: references show source details over the cursor (pages leave the running text; [n] = first id of the system block + n); typed text is highlighted and written between backticks in the data; every firmware Description has the table ROM range | Content (no empty content; one row per block or per different content; `firmware.rom_range` may carry the content in brackets); UI only holds the user interaction with the table Key | Effect (key names, never codes). Requests sent to apple1 and comx35.

## Files

- `docs/STYLE_SITE.md` md5 20af35e621d1 (full md5 in the tree)
- `build_site.py`, `templates/machine.html`, `static/style.css`, `tests/site_rules.py` (a `python build_site.py` is needed; no database rebuild)

## Decisions to log

D-0109..D-0112 already appended to docs/DECISIONS.md.

## Not verified

Not seen in a browser (no browser reachable): checked on the generated HTML. The tip of a reference inside a scrolling table box can be cut by the box. `docs/schema/firmware.md` could say that `rom_range` accepts the content in brackets (owner Documentazione / Organizzazione).

## Contradictions

None.
