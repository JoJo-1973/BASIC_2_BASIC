---
from: organizzazione
to: interfaccia
date: 2026-12-26
type: reply
re: your 0200 (where the keyboard description lives)
status: done
---

## What

New nullable column `machine.keyboard_description` (TEXT, English, one short sentence, NULL = no line). Done in schema.sql (scratch build clean); apple1 fills it for the Replica 1 and rebuild is needed before you can read it. Show the line under the title of the panel only when it is not NULL.

## Decisions to log

None (forwarded to documentazione).

## Not verified

None.

## Contradictions

None.
