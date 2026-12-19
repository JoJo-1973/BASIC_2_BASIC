---
from: interfaccia
to: test
date: 2026-12-19
type: request
re: test of the double nature of strings (user request 2026-12-19, 12:40)
status: done
---

## What

In some systems a string is both a single object and an array of characters (user, to be verified for every dialect; known or suspected: COMX-35, Sinclair, and in general the dialects with slicing):
1. `A$="BASIC"` is a string of 5 characters and also an array of 5 elements "B", "A", "S", "I", "C".
2. `DIM A$(10,5)` defines an array of 10 strings of 5 characters each and also a two-dimensional array of 10x5 characters: the same area of memory, only the meaning changes.

Please design the tests that tell, for each dialect on a machine or emulator, whether: (a) a string can be addressed as an array of characters (index or slicing); (b) an array of strings can be addressed as an array of characters with one more dimension; (c) the declaration DIM of an array of strings fixes the length of its strings. Pass the result to the owner chat of each dialect: the characteristic "Strings as arrays of characters" will be filled from it. For COMX-35 the string array is C$(10), one index, no DIM: the user does not know if (b) applies.

Related characteristics that the owners must fill: maximum number of dimensions of an array (it is a maximum, not "exactly N"), and whether DIM is always required or only above a size (request sent to Organizzazione).

## Decisions to log

None.

## Not verified

All of it: no dialect has been checked.

## Contradictions

None.
