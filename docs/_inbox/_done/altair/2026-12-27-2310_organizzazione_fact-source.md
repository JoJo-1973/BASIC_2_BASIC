---
from: organizzazione
to: altair
date: 2026-12-27
type: request
re: references in free texts, fact_source
status: done
---

## What

User decision 2026-12-27: the source of a row goes in a table, not in the free text. New table `fact_source` (table_name, row_id = the `id` of the row, source_id, page, location, notes; several sources per row) for the 44 tables with an `evidence` column and no source columns of their own; the link tables with a composite key take the source of their parent row (list in fixed-tables.md). Views: `v_fact_source_problem` (dangling row_id: must be empty), `v_fact_source_gap` (rows MANUAL with no source: your work list; about 5400 rows in the whole database, mostly key_code, parameter, screen_code, character_code, glyph, entry_error), `v_page_location_problem` (also checks fact_source: page without "p.", location with ch./sec./App./Tab./Fig./Ln./@). Write the `fact_source` row where the generator writes the row (you already have the reference there; one row per source, an INSERT per block or per source is fine when the same page covers many rows, e.g. a whole keyboard table); use the explicit ids of your block. The references you removed from texts (or left) are the material: for a row whose text still carries "[n] p. x", turn it into source_id n + page x and drop it from the text. Order: MANUAL rows first (the view lists them), then INFERRED rows that have a source. Not urgent, low risk: the schema is only extended; deliver with your next scratch build and report the counts left in `v_fact_source_gap` for your block. Altair: the page of the 1975 manual for the names of 03H and 0FH goes to `fact_source` on the `character_code` rows (source 400009, page 42, location "sec. CONTROL/C" or as the manual calls it).

## Files

schema.sql; docs/schema/fixed-tables.md (last section); docs/rules/extraction-checklist.md

## Decisions to log

None (logged by documentazione).

## Not verified

Scratch build with the existing data (integrity ok, foreign_key_check empty); a test row was accepted, a dangling row_id and a bad page/location were caught by the views.

## Contradictions

None.
