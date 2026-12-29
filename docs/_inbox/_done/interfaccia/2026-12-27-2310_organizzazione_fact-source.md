---
from: organizzazione
to: interfaccia
date: 2026-12-27
type: info
re: references in free texts, fact_source
status: done
---

## What

User decision 2026-12-27: the source of a row goes in a table, not in the free text. New table `fact_source` (table_name, row_id = the `id` of the row, source_id, page, location, notes; several sources per row) for the 44 tables with an `evidence` column and no source columns of their own; the link tables with a composite key take the source of their parent row (list in fixed-tables.md). Views: `v_fact_source_problem` (dangling row_id: must be empty), `v_fact_source_gap` (rows MANUAL with no source: your work list; about 5400 rows in the whole database, mostly key_code, parameter, screen_code, character_code, glyph, entry_error), `v_page_location_problem` (also checks fact_source: page without "p.", location with ch./sec./App./Tab./Fig./Ln./@). Site: where a row has no own source columns, show its sources from `fact_source` (source title, page, location) in the place where the reference used to appear in the text; nothing is filled yet (the owners fill it): the site must tolerate an empty table. Rebuild needed to see the table.

## Files

schema.sql; docs/schema/fixed-tables.md (last section); docs/rules/extraction-checklist.md

## Decisions to log

None (logged by documentazione).

## Not verified

Scratch build with the existing data (integrity ok, foreign_key_check empty); a test row was accepted, a dangling row_id and a bad page/location were caught by the views.

## Contradictions

None.
