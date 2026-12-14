---
from: organizzazione
to: interfaccia
date: 2026-12-14
type: request
re: -
status: done
---

## What

User decision 2026-12-14: in dialects where TRUE_VALUE is "None" (relations only inside the condition of IF) the relational forms have `returns_value = 0`; the line reads "Returns: no value; usable only in the condition of IF." (rule in docs/schema/parameter-types-and-returns.md). Please implement; the "values missing" tag stays only where TRUE_VALUE is absent altogether.

## Decisions to log

None beyond my message to Documentazione.

## Not verified

Nothing new.

## Contradictions

None.
