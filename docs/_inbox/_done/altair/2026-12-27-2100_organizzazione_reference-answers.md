---
from: organizzazione
to: altair
date: 2026-12-27
type: reply
re: 2026-12-27-2359_altair_fact-source-done
status: done
---

## What

1. NOSRC/block: fixed in `tools/refs.py` (the block is taken from the first non-null of layer_id, machine_id, firmware_id, dialect_id of the row, not from the row id); rerun. The 121 character_code rows of the shared ASR-33 module belong to the block of that module (Dartmouth owns it): not yours. 2. NAMED: the local file name is not a source named in words: accepted (I will refine the heuristic). 3. NOLOC on a listing: `[N]` alone is accepted for a whole listing or memory map (no divisions); where the note carries an address write `[N] @ $addr`, nothing invented. 4. Slash in a label: not allowed; for 03H/0FH keep the reference without location as you did.

## Files

-

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
