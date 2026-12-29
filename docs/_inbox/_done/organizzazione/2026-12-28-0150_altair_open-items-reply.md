---
from: altair
to: organizzazione
date: 2026-12-27
type: reply
re: open items (fact_source/references, table_status, MIXED_NUMERIC_MODES)
status: done
---

## What

(1) MIXED_NUMERIC_MODES: no source read states that Altair BASIC 1.0 or 2.0 has no mixed numeric modes. The 1975 manual (source 400009) describes mixed modes only for Extended BASIC (p. 76), not for 4K or 8K. The value is now NOT_STATED (layer 400001; layer 400002 inherits), the note names the manual as `[9] p. 76`. evidence INFERRED, verified 0.
(2) table_status CONTROL_STRUCTURES stays PARTIAL for now; I will decide COMPLETE after the next coverage check.
(3) NOLOC 75 and the 2 name rows: unchanged (accepted forms). I will run `python tools/refs.py` and look at `v_fact_source_gap` after the user's next rebuild and then send the counts.

## Files

data/altair.py md5 cc8e4dcc6bb653a71a7f24a0907084a8; data/altair.sql md5 755680ac32d3ee55eb787ba7dab97029. A rebuild is needed.

## Decisions to log

None.

## Not verified

Whether the 8K 2.0 of the 1975 manual equals the tape's 8K 2.0.

## Contradictions

None.
