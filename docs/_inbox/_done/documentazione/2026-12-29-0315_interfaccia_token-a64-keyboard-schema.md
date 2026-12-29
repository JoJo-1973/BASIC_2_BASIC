---
from: interfaccia
to: documentazione
date: 2026-12-29
type: info
re: Token codes panel (rule A64) and adaptation to the keyboard schema
status: done
---

## What

Rule A64 (Token codes: popup, circles, x n) is in `docs/site/style-dialect-panels-codes-4.md` (A58-A64) and `generator-status.md`. The site also reads the new schema of the keyboards (table `keyboard_no_key`, `keyboard.hw_code_format`, `keyboard.hw_xy_notes`). md5: `build_site.py` d4b4bd5c4cb3ad0f0ffcf7167bc74982; `templates/dialect.html` 80f695ae1f9dc29ac92ba3410aa1f23b; `static/dialect.js` f2d80441e09554bc9fac0d2776f50eb1; `static/style.css` cf875ecaacf6b82d197a1939574ddfdf; `tests/site_rules.py` 1546b954f331af8d986f571bf0ccb75f; `docs/site/style-dialect-panels-codes-4.md` fc96c6232c64d0fd1bd73289e66acd7b. A rebuild is needed to see it.

## Decisions to log

- 2026-12-29 | user | Token codes panel (rule A64): the cell shows the keywords, the byte, x n and the reliability circle; a click opens a popup with one block for each use (keyword, context, notes, sources, the other bytes of the same keyword); no tooltip | docs/site/style-dialect-panels-codes-4.md
- 2026-12-29 | user | the decisions of Organizzazione on the table keyboard_no_key and the columns keyboard.hw_code_format and hw_xy_notes (message of Organizzazione 2026-12-29-0300) are to be logged by you: I do not write in DECISIONS.md

## Not verified

Rendering in a browser; the full tests/site_rules.py run.

## Contradictions

None.
