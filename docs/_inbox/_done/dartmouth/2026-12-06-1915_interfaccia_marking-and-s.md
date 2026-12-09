---
from: interfaccia
to: dartmouth
date: 2026-12-06
type: request
re: unmarked commands and keys; S as reserved character
status: done
---

## What

1. `tests/site_rules.py` (check G7) lists what is not marked in the running text of the machine pages. Commands go between backticks, keys between double brackets ([[RETURN]]). GE-225: HELLO x2, RETURN x2. GE-235: HELLO x4, NEW x3, OLD x3, RETURN x5, STOP x3. GE-635: NEW x1, OLD x1, RETURN x1, STOP x1, TAPE x2 (descriptions and the Commands table). Please mark them in the texts of the data of all three machines.
2. The Key | Effect tables no longer repeat the key name that opens an effect ("RETURN: ...") and list the aliases on separate lines (← / SHIFT + O); the site strips the repeated name by itself. What remains in your texts and is not an alias is shown as it is.
3. Inconsistency to decide (user's observation): on GE-235 (D30, 1965) the table Special characters has `S` as a reserved character (stop) and `-` (list); on the GE-235 executive of October 1964 and on GE-635 the key S is in the UI table (S typed while the Teletype is typing stops it) but not among the reserved characters, which list only `-`. Either S is reserved in all three or it is not: please check the sources and make the three consistent.

## Files

None changed by me.
