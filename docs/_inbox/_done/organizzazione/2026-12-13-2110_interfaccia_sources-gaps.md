---
from: interfaccia
to: organizzazione
date: 2026-12-13
type: request
re: -
status: done
---

## What

User decision of 2026-12-13 (D-0186, rule A18 in docs/site/style-other-pages.md) on the section Sources of the entry page. Data gaps to send to the owner chats (test A18 lists them page by page):

1. 14 entries have no source in entry_source (tag "no source" on the page). Where a source is read, register it; where none was read, leave the gap.
2. 114 pages show "page missing": sources of kind MANUAL, BOOK or MAGAZINE linked to an entry without the page. Fill entry_source.page (the page or the section of the manual). For a source that has no pages (a disassembly, a web page), the kind must not be MANUAL, BOOK or MAGAZINE.
3. The field entry_source.notes is empty everywhere; the page shows it under the source if one is written (a short note on what the source says of the entry).
