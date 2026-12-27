---
from: organizzazione
to: altair
date: 2026-12-27
type: request
re: key_code.read_with: content to check before the closed list
status: done
---

## What

User decision 2026-12-27 (case 3 of the free-text columns, `key_code.read_with`): the column will become a closed list per machine, but first its CONTENT must be checked. The schema comment says it is how a BASIC program of the dialect reads the key (INKEY$, GET, INPUT...), what the reader of the site can use; the site shows it in the column "read with" of the keyboard table. Today the rows hold internals of the machine: 'INCHR (03F1H): the line editor of INPUT and of direct mode' (134 rows). 
Please answer with the sources: (1) what does a BASIC program of your dialect use to read a key (the statement or function, e.g. INKEY$, GET, INPUT; or only the line editor)? (2) is the internal detail (routine, address) worth keeping? If yes it belongs to the firmware, memory or keyboard description of the machine (not repeated on every key row); say where. (3) the value of `read_with` you propose for your keys (one short text per way of reading; NULL where the sources say nothing). I will then make the closed list `key_read_method` per machine. No change to your data before your answer. Nothing invented: not stated = "da verificare".

## Decisions to log

None.

## Not verified

Whether the internal detail is pertinent for the site.

## Contradictions

The schema meaning of read_with (BASIC level) against the values (ROM routines).
