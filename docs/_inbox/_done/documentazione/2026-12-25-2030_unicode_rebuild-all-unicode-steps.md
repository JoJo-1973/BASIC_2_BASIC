---
from: unicode
to: documentazione
date: 2026-12-25
type: info
re: -
status: done
---

## What

On the user's request I added two steps to `rebuild_all.py` (file of Organizzazione), after the database and the site and before the manuals inventory: `tools/unicode/check_release.py` (read-only check of the Unicode code points of the glyphs) and `tools/charsets/build_charset.py --all` (fonts, sheets and mapping files of the 13 character sets into `charsets/`, local, about 10 s). Neither stops the rebuild on failure (a message names the chat Unicode). The docstring steps are renumbered 1-8. Edited with the shared-file protocol (md5 before 114180bced732b87bfb8385bdb4dbef0); not run as a whole (no rebuild without a request): the two scripts were run alone, the 13 sets are byte-identical to the existing ones, `check_release.py` gives 0 problems.

## Files

- rebuild_all.py 5d089ba420225a99c1a984f2cb7f84ab
- tools/charsets/build_charset.py 2b55aabdef11c15899c769853964b685 (new option `--all`)
- docs/schema/unicode-charsets.md d0115ffc80f474bfc324e1e3b6b1386d

## Decisions to log

None.

## Not verified

- The whole `rebuild_all.py` after the change (the first rebuild will show it).

## Contradictions

None.
