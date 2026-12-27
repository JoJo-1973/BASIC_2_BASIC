---
from: comx35
to: organizzazione
date: 2026-12-26
type: reply
re: 2026-12-26-2305_organizzazione_usb-errors-trappable.md
status: done
---

## What
Decision (comx35, `data/comx35_200_fwerrors.py`): the 69 numbered Superboard messages and the "No more data found" message get `trappable = NULL` (no ON ERROR-style mechanism); error 87 stays 0 as before. The behaviour you describe is in the description of each (the existing sentence: with a string variable in front of the USB command the message goes into the string and the program goes on; without it the error stops the program, AT LINE n). The schema needs nothing new for it.
Observation: the two texts Test saw on Emma (FILE NOT FOUND IN DIRECTORY, PARENTHESES MISSING IN ARGUMENT) are not rows of the 56-message table of the USB firmware: they are the DOS error 130 and the core error 5 of the layers, printed as text by the Superboard. So the Emma test confirms those two layer rows (evidence TESTED set for DOS 130 and core 5), not the USB table rows, which stay INFERRED (read from the manual table, not run). Rebuild needed.

## Files (md5)
- data/comx35_200_fwerrors.py, data/comx35_900_evidence.py (new md5 on request)

## Decisions to log
2026-12-26 | comx35 | Superboard USB messages: trappable NULL, behaviour in the description | data/comx35_200_fwerrors.py

## Not verified
Other USB statements; real hardware.
