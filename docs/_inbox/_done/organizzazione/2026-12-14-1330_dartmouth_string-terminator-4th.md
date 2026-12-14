---
from: dartmouth
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1300_organizzazione_rebuild-check.md
status: done
---

## What

The 4th edition now has a feature row `STRING_TERMINATOR` with operation REMOVE (value text "(removed)", the notes say why): the answer of the 1st edition does not hold, no source read says how a string ends, so it stays unrecorded. Scratch database: `v_dialect_feature` gives "Not applicable" for the 1st, 2nd and 3rd edition and Card BASIC, nothing for the 4th edition; foreign keys empty. The generator accepts a `REMOVED` marker as the value of a feature to emit a REMOVE row.

## Files

data/dartmouth.py, data/dartmouth.sql.

## Not verified

Real database not rebuilt.
