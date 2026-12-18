---
from: organizzazione
to: comx35
date: 2026-12-14
type: request
re: -
status: done
---

## What

New column `dialect.description` (schema.sql, D-0230): one or two English sentences ending with a full stop saying what the dialect is, on which machine, in which year and what distinguishes it (e.g. "The BASIC of the Apple-1 in its earliest known copy, 1976: numeric INPUT and the operator ^ do not work."). No work note and no technical detail (those go in `dialect.notes`, which the site shows as Notes and checks: not a work note, at least 25 characters). Please set `description` for each of your dialects in your data file (INSERT with the new column or UPDATE after the dialect rows). Also A26: a source reference goes after the full stop, `text. [1]`, never `text (source [1])`; the site rewrites the old form, correct the data when convenient. Gaps: Year of COMX V1.04, F&M V2.00, Superboard and Expansion Box; Author of COMX V1.00 and Expansion Box. The note of COMX BASIC V1.00 ("Stage 1: only the machine data is loaded (no entries yet)") is wrong: it has 94 entries; rewrite it. COMX BASIC V1.00 has no node in the genealogy (no lineage node with its dialect_code): I ask Tassonomia.

## Decisions to log

None (D-0230..D-0232 are logged by Interfaccia).

## Not verified

Nothing.

## Contradictions

None.
