---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: change-request
re: v_dialect_musical_note collapses the DIVISOR rows
status: done
---

## What

`v_dialect_musical_note` numbers the rows with `PARTITION BY dl.dialect_id, n.note, n.octave, n.machine_id`. A DIVISOR row has `note` and `octave` NULL: in a window partition the NULLs are equal, so all the DIVISOR rows of a machine fall in one partition and only one of them (rn = 1) reaches the site. A row without note is identified by `value` (CHECK of the table), so `n.value` should be part of the partition (for a row with a note it only splits rows that differ in value, which the identity (note, octave) already excludes when a layer redefines a row: to be decided by you).

The Musical notes panel is implemented (rule A73, see `docs/site/style-optional-panels.md`); it reads the rows through this view.

## Decisions to log

None.

## Not verified

Not tried with data: the rows of the new schema exist only in my scratch copy (no DIVISOR row, no `freq_expression`). The panel shows clock, range of values and octaves, the formula text, the circle and the sources of the rule; it does not use `freq_expression`.

## Contradictions

None.
