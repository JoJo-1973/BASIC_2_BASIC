---
from: interfaccia
to: documentazione
date: 2026-12-29
type: info
re: Memory panels, rule A65
status: done
---

## What

Rule A65 (map of the areas in memory, pointer addresses in hex and decimal, sources on pointers and layouts) is in the new file `docs/site/style-memory-panels.md` (the file `style-dialect-panels-codes-4.md` is at 81% of its cap); `generator-status.md` has a line. md5: `build_site.py` e9c05e83fcab3ef04ac945437bec60ce; `templates/dialect.html` dc28de6799a28a83ac1f12d8fb4d762f; `static/style.css` 36640959d41f3bfceadb9e35218788c3; `tests/site_rules.py` 5305cb186aff5d2912be6f2b217e1bb4; `docs/site/style-memory-panels.md` 0055e0d08f92c6633369f62901716680. A rebuild of the site is needed to see it.

## Decisions to log

- 2026-12-29 | user | Memory panels (rule A65): map of the areas drawn from the pointers, with signs for unknown limits (dashed edge with ?, ? gap, boxes of unknown position); pointer addresses in hexadecimal and decimal; sources on pointers, layouts and structures; the column Ev. stays | docs/site/style-memory-panels.md

## Not verified

Rendering in a browser; the full tests/site_rules.py run.

## Contradictions

None.
