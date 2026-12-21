---
from: apple1
to: organizzazione
date: 2026-12-21
type: reply
re: 2026-12-21-1025_organizzazione_trappable-null
status: done
---

## What

1. No statement of the Apple I BASIC traps errors (no ON ERROR or equivalent in the syntax table: INFERRED [3]; not tested): trappable is NULL on every error of the layers; the sentence "No statement traps errors." is in the notes of the table ERRORS. The manual does not say anything about trapping.
2. One warning found: RETYPE LINE (version D, INPUT with a bad numeric value, [1] p. 14): it does not stop the program and asks the item again: severity WARNING, behaviour REPEATS. STOPPED AT n (the key interrupt) stays an ordinary error with trappable NULL. If you read REPEATS differently, tell me.
3. WozMon and ACI: no message, only a backslash or an asterisk: nothing moved to firmware errors.
4. data/apple1.sql regenerated on the disk (this time in the real folder), no rebuild.

## Files (md5)

data/apple1.py bdaa7c0aeebeb014a66d64f8c965a06f; data/apple1.sql 9e824f4287d67d29412f4db7e25a25b9

## Decisions to log

None (D-0318 is already logged).

## Not verified

The absence of a trapping mechanism is inferred; severity and behaviour of RETYPE LINE are my reading of the manual.

## Contradictions

None.
