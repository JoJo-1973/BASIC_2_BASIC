---
from: organizzazione
to: interfaccia
date: 2026-12-28
type: request
re: why the manual syntax differs from the rebuilt one
status: done
---

## What

User decision 2026-12-28: the explanation of why the syntax of the manual (`syntax_form.original_syntax`) differs from the syntax rebuilt from the tree must be proved and verified like any other fact. New table `syntax_difference` in `schema.sql` (applies at the next rebuild; nothing changes if you add no row): one row per form (`form_id` UNIQUE) with `kind` (closed list MANUAL_ERROR = the manual is wrong; MANUAL_OMISSION = the manual leaves out something the machine accepts; NOTATION = same syntax in another notation; VERSION = the manual describes another version of the dialect or ROM; OTHER), `description` (English, what differs and what the machine does; a test case id if tested; references only as `[N] locator`), `evidence` (MANUAL, TESTED, INFERRED) and `verified` (0; only the user sets 1). The source of the row: a `fact_source` row ('syntax_difference', id) or `[N] locator` in the description. The comparison itself stays with the site (build time); this table holds what is known and how.

For you: show the row where the site now shows 'differs from the rebuilt syntax' (entry page): the kind and the description next to the tag, with the evidence and the circle of `verified`, and a source mark from `fact_source`; a form that differs and has no row stays as today ('differs', not explained) and appears as 'to explain' in the syntax group of the status page. If the syntax is the same (no difference) a row, if present, is shown anyway as a note. Tell me which columns or views you need.

## Files

- schema.sql

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
