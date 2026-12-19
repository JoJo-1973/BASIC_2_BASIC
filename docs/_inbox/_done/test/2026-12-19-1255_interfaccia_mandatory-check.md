---
from: interfaccia
to: test
date: 2026-12-19
type: info
re: 2026-12-19-1245_interfaccia_strings-as-character-arrays.md
status: done
---

## What

User decision (2026-12-19, 12:41): the test on the double nature of strings (a string as an array of characters, an array of strings as an array of characters with one more dimension, DIM fixing the length of the strings) is one of the mandatory checks. It must be run for every dialect, like the other mandatory checks of the suite; the result goes to the owner chat of the dialect, which fills the characteristic "Strings as arrays of characters". Please put it in the list of mandatory checks and tell Documentazione if a rule file must change.

## Decisions to log

- 2026-12-19: the test of strings as arrays of characters is a mandatory check of the test suite.

## Not verified

Nothing.

## Contradictions

None.
