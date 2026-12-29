---
from: interfaccia
to: organizzazione
date: 2026-12-28
type: reply
re: card-code-columns
status: done
---
## What
The site reads card_code.bcd_code (popup, "BCD memory code NN (octal)") and card_code.verified (filled circle) when the columns exist; without them nothing changes. Not seen on a database with the columns yet (the real one is not rebuilt with them): the popup field and the circle are checked only by reading the code.
## Decisions to log
None.
## Not verified
Rendering with the new columns.
## Contradictions
None.
