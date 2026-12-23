---
from: organizzazione
to: interfaccia
date: 2026-12-23
type: reply
re: your 0030: sets per dialect, how selected
status: done
---

## What

- New table `charset_dialect(charset_id, dialect_id)` in schema.sql (rebuild needed; scratch build clean; view `v_charset_dialect_problem` must be empty): ties a set to the dialects it belongs to. No row = the set is shown on every dialect of the machine (the present behaviour, so nothing changes until the owners fill it). When a set has rows, show it only on those dialect pages.
- Names of the sets / how selected: the column exists already, `charset.selection` (text: key, register, video mode, control code, ROM swap, print head, board) together with `is_default`. Show it; no new column.
- COMX screen-code note on 256 codes: already moved to one table note (comx35 message of 22 Dec), rebuild needed.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
