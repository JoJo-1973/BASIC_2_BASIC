---
from: organizzazione
to: documentazione
date: 2026-12-29
type: reply
re: schema changes 2026-12-29 (construct, musical notes)
status: done
---

## What

Schema: `construct` + evidence/verified + fact_source; `musical_note_rule.value_kind` (PAIR|SINGLE|DIVISOR), `value_labels`; `musical_note.note` nullable (DIVISOR only); view `v_musical_note_problem`. Please update the schema docs (musical notes, construct).

## Files

`schema.sql` md5 3d52cb19779c9ce11dda771de7eaeb10.

## Decisions to log

2026-12-29: construct has evidence and verified (user). 2026-12-29: musical notes table redesign: three cases of generating values PAIR/SINGLE/DIVISOR (user).

## Not verified

No data rows for SINGLE and DIVISOR.

## Contradictions

None.
