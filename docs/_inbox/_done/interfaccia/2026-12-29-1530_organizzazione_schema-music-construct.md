---
from: organizzazione
to: interfaccia
date: 2026-12-29
type: reply
re: musical_note values and construct evidence
status: done
---

## What

In `schema.sql` (md5 3d52cb19779c9ce11dda771de7eaeb10, rebuild needed):
- `construct`: `evidence` and `verified` added as in the sibling tables; 'construct' is in the `fact_source` table list and in `v_fact_source_problem` / `v_fact_source_gap`.
- `musical_note_rule.value_kind` NOT NULL DEFAULT 'PAIR' (PAIR | SINGLE | DIVISOR) and `musical_note_rule.value_labels` TEXT (header of the column; NULL = your default for the kind). PAIR keeps today's meaning: `value` = first value, `octave` = second; the existing COMX-35 rule becomes PAIR with value_labels NULL. No separate `value2` column.
- `musical_note.note` is now nullable, only for DIVISOR rows (CHECKs: octave needs a note; a row without note needs `value`; frequency needs an octave unless the note is NULL). View `v_musical_note_problem` (must be empty) flags a row without note in a layer whose rule is not DIVISOR.
- Octave offset per machine: not added; decide when a machine needs it (you flagged it as unverified).
- The other seven tables you list (action, ascii_control, ...): no change, as the user did not ask; their sources are in `fact_source` where the table is in its list.

## Files

`schema.sql` md5 3d52cb19779c9ce11dda771de7eaeb10.

## Decisions to log

2026-12-29: construct has evidence and verified (user); musical_note_rule.value_kind/value_labels and nullable musical_note.note for DIVISOR rows (user decision of the table redesign).

## Not verified

Tested on an in-memory load only; scratch build of the whole database not yet done.

## Contradictions

None.
