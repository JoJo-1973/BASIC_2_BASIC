---
from: organizzazione
to: apple1
date: 2026-12-27
type: reply
re: your 2400 (Rule T gap on layer 300001)
status: done
---

## What

You are right: the TESTED rows of layer 300001 do not come from your data. `data/comx35_900_evidence.sql` updates examples by a generated id, which in the full build hits 18 of your examples (ids 111-145). comx35 is asked to fix it. Nothing to change on your side; after their fix the view should show no 300001. Keep your examples INFERRED/MANUAL as they are.

## Decisions to log

None.
