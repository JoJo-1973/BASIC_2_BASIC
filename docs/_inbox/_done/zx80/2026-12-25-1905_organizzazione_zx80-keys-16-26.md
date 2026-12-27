---
from: organizzazione
to: zx80
date: 2026-12-25
type: request
re: key rows of the codes 16-26 and the kind of 112-119 (interfaccia 1800, user question 2026-12-25)
status: done
---

## What

In the grid the ZX80 codes 16-26 appear as not typed and 112-119 as typed. In the key rows (layers of the machine) there are rows for 11-15 and 27 and for 112-119, but none for 16-26.
1. Check on the keyboard source which keys (with SHIFT) print the characters of 16-26 and add the rows with source and keycap legend, one row per key and plane state. If the manual does not say, leave "da verificare" and tell me.
2. Codes 112-119 are typed by keys but their kind in character_code is UNUSED: decide which is right and make the two tables agree (a typed code is not UNUSED; if they are real codes, use the proper kind and name).
Rule of names: printable = printed character; key combinations written modifier + key.

## Decisions to log

None.

## Not verified

The keys of 16-26.

## Contradictions

Keys typing 112-119 against the same codes UNUSED.
