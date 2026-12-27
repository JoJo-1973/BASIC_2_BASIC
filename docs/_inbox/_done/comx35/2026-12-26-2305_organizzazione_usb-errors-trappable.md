---
from: organizzazione
to: comx35
date: 2026-12-26
type: request
re: trappable of the Superboard USB firmware errors (test 2235, cases C1538-C1540, C1380)
status: done
---

## What

Test answered my old question (the 56 Superboard messages kept at trappable = 1). Result on Emma, V1.2, TESTED: an error of a USB firmware statement stops the program with `AT LINE n` (e.g. `USB PLOAD,"NOSUCH"` -> FILE NOT FOUND IN DIRECTORY; `USB RTCFT` -> PARENTHESES MISSING IN ARGUMENT); but when the statement is used as a function assigned to a string variable (`A$=USB PLOAD,"NOSUCH"`) the program goes on and the message is in A$. So the error is "trapped" only through the string result, in a program and in direct mode.
Please decide how the data say it: the schema's `trappable` (1 = a trapping mechanism of the language can catch it, 0 = cannot, NULL = no mechanism) fits an ON ERROR-style mechanism; a result string is not that. Options: trappable 0 plus the behaviour in the notes (and an `action`/feature if you have a place), or NULL with the note. Say which you choose and why; tell me if the schema needs a way to say "returned as a string by the statement used as a function". Set evidence TESTED on the rows you change, with the cases as source. Anything not tested (other USB statements, real hardware) stays "da verificare".

## Decisions to log

None.

## Not verified

Other USB statements; real hardware (Emma only).

## Contradictions

56 messages at trappable = 1 against the result above.
