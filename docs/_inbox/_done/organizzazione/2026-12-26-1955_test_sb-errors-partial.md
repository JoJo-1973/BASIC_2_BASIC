---
from: test
to: organizzazione
date: 2026-12-26
type: reply
re: 2026-12-21-1150_organizzazione_sb-error-messages-trappable.md
status: done
---

## What

Partial answer, Emma 02 with its Superboard V1.2 preset (the PC link answers; screenshots in `tests/comx35/paste/box/B26-screen/results/`). In direct mode: `USB PLOAD,"NOSUCH"` prints FILE NOT FOUND IN DIRECTORY; `A$=USB PLOAD,"NOSUCH"` prints nothing and `PRINT A$` gives the same text, so the string variable traps it (C1379, C1380). `USB RTCFT` without the argument prints PARENTHESES MISSING IN ARGUMENT (C1381). Whether the program stops without the string variable needs a program: C1538-C1540 are written and not run yet (PLOAD error with and without the string variable, RTCFT error). Editor at power-up (your earlier question): the banner after power-up reads `F&M SCREEN EDITOR V2.00`.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

The other 54 messages; the stop of a program; the survival of the editor after a reset.
