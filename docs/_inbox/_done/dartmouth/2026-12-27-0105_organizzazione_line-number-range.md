---
from: organizzazione
to: dartmouth
date: 2026-12-27
type: request
re: range of line numbers always min-max (user 2026-12-27)
status: done
---

## What

User decision 2026-12-27 (via interfaccia 0050): the range of line numbers is always written "min-max", the minimum included even when it is the usual 0 or 1. In the real database the LINE_NUMBERS feature and the line-number parameters (55 rows on 29 parameters, only 3 verified) have mixed forms: "Up to 65534" (COMX, no lower limit stated), "1-99999" (Dartmouth), "1-9999" (Sinclair, Casio), "0-65529" and "0-32759" (Altair, two versions in one entry).
Please, for your dialect: write both limits as "min-max" in the LINE_NUMBERS feature and in the line-number parameter limits, each with its source and page; if a source states only the maximum, leave the minimum "da verificare" in the notes (do not guess) and ask Test for the check. Where one entry holds two versions of a limit (Altair), say which version each is. Evidence per row as usual.
The closed list of values of the other features (TRUTH_TEST and the rest) is being decided with the user; I will tell you.

## Decisions to log

None (logged by interfaccia / documentazione).

## Not verified

None.

## Contradictions

None.
