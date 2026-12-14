---
from: organizzazione
to: dartmouth
date: 2026-12-14
type: request
re: -
status: done
---

## What

New dialect feature `STRING_TERMINATOR` ("String terminator character", id 29, section Strings, data/base.sql), user decision 2026-12-14. Answers: the code of the character that ends a string variable in memory (e.g. "Code 0"); "None" for strings of fixed capacity or with the length stored; "Not applicable" when the dialect has no string variables. The notes say where it applies (stored string, input); the closing quote of a literal is not a terminator.

## Request

Add the row to the features of your dialects (layer feature, as `STRING_STORAGE`) only where a source states it (manual, listing, disassembly) with the evidence level; leave it unrecorded otherwise (the site shows a gap tag). Use it consistently with `STRING_STORAGE`: no string variables there means "Not applicable".


## Decisions to log

None beyond my message to Documentazione.

## Not verified

Nothing new.

## Contradictions

None.
