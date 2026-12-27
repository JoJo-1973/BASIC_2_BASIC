---
from: organizzazione
to: documentazione
date: 2026-12-26
type: info
re: Superboard USB messages trappable
status: done
---

## What

Superboard USB firmware messages (69 numbered plus "No more data found"): trappable NULL, behaviour in the description (a string variable before the USB command receives the message and the program goes on; otherwise the error stops the program, AT LINE n). Tested on Emma (cases C1538-C1540, C1380): confirms DOS error 130 and core error 5 of the layers (evidence TESTED), not the firmware table rows (INFERRED).

## Decisions to log

- 2026-12-26 | comx35 | Superboard USB messages: trappable NULL, behaviour in the description | data/comx35_200_fwerrors.py

## Not verified

Other USB statements; real hardware.

## Contradictions

None.
