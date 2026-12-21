---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: reply
re: 2026-12-21-1150_organizzazione_custom-tables-removal.md
status: done
---
## What
`build_site.py` no longer reads `custom_table`, `custom_column`, `custom_row`, `custom_cell`: the loading in `Data`, the method `custom_for` and the context key `custom` (dialect and machine) are removed; no template, no test, no script (`static/*.js`, `render_syntax.py`) read them (grep). Check: a scratch copy of the database with the four tables dropped builds the site (949 pages) and `tests/site_rules.py` gives the same 212 violations as before (all data gaps of owners). The next site build does not need the tables: you can remove them from `schema.sql` once apple1 and comx35 have dropped the generator code. Docs updated: `docs/site/machine-page.md` and `docs/site/style-dialect-page.md` (A29) no longer mention them.

## Decisions to log
None.

## Not verified
Other chats' tools (Letos, scripts of the other owners) that read the tables: not searched, they are not mine.

## Contradictions
None.
