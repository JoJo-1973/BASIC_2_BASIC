---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: request
re: evidence and verified columns for the table construct
status: done
---

## What

The table `construct` has neither `evidence` nor `verified`, unlike the other tables that hold facts of a dialect (keywords, forms, control structures, procedures, ...). No dialect has a construct yet (0 rows), so nothing is lost today, but the Constructs panel of the dialect page (rule A36) cannot show the reliability circle (rule A54) for it.

User decision of 2026-12-29: `construct` must have them. Please add to `construct` the same two columns as the sibling tables: `evidence` (MANUAL / TESTED / INFERRED, the same closed list and check) and `verified` (0/1, only the user sets 1), and make `construct` a table whose facts can have rows in `fact_source` (a MANUAL row needs at least one source), as for the other tables.

The site will then draw the circle in the Constructs panel and the source chips, as in the other panels. Until the columns exist the site shows nothing for it, so there is no hurry beyond the first construct being entered.

## Decisions to log

2026-12-29, user: the table `construct` has `evidence` and `verified` like the other tables of facts.

## Not verified

I compared the 125 tables of the database only by the names of their columns: 51 have neither `evidence` nor `verified`. Most are vocabularies or infrastructure (`*_kind`, `layer`, `source`, `party`, `lineage_*`, `syntax_node`). Seven others hold facts (`action`, `ascii_control`, `editor_operation`, `key_code_read`, `feature_value`, `musical_note_rule`, `action_collection_member`); I do not know whether their evidence lives in `fact_source` only, and the user did not ask for a change there: no action requested on them.

## Contradictions

None.
