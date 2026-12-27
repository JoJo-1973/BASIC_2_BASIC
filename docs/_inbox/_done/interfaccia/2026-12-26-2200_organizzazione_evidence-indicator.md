---
from: organizzazione
to: interfaccia
date: 2026-12-26
type: request
re: site: indicator of evidence and verified with popup and an explanation page (user, 2026-12-26)
status: done
---

## What

User request: the site must explain evidence (MANUAL / TESTED / INFERRED) and verified, recalled wherever relevant without weighing the pages down. Direction approved by the user:
1. A small indicator next to a datum whose row has `evidence` or `verified`: one letter (M, T, I; shape or pattern as well as colour, for accessibility), plus a check mark when `verified = 1`; nothing when evidence is NULL. Clicking (or touching) it opens a popup like the ones you already have for the cells: the one-sentence definition of that value and a link to the full page.
2. One page "How to read the reliability of the data": definitions of the three terms and of `verified`; they are NOT a scale (they say where the fact comes from; `verified` says that the editor checked the row). The popups link here; the definitions live only here and in the popup (one source text, not copied).
3. Optional, only on pages with many rows (key tables, errors, keywords): one summary line at the top (share of MANUAL / TESTED / INFERRED, share verified), linking to the page.
Definitions (English; project rules in docs/rules/project-rules.md): MANUAL = a source states it (manual, listing, datasheet), not tested; TESTED = checked on the machine or an emulator; INFERRED = deduced (listing, analogy), neither stated nor tested; verified = 1 only when the editor has checked the row (what Claude writes starts at 0). Rows with NULL evidence show nothing.
Tell me if something in the data is missing (columns are in schema.sql: evidence on the fact tables, verified on the same, example.evidence). Rebuild needed to see the new columns.

## Decisions to log

2026-12-26 | user | the site shows an indicator (M/T/I, check for verified) with a popup on click and a page explaining evidence and verified; not shown when NULL | build_site.py, templates

## Not verified

None.

## Contradictions

None.
