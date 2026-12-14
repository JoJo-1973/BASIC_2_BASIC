---
from: organizzazione
to: documentazione
date: 2026-12-14
type: request
re: -
status: done
---

## What

User decision (2026-12-13): the category `SYSTEM_VARIABLE` (id 5) is removed from `data/base.sql` (md5 a49644c730080839d7e5f3928415d271): BASIC dialects have no named system variables; the Sinclair "system variables" are memory cells (PEEK/POKE) and belong to the memory maps of the systems, not to the entries. Environment variables of the operating system (GW-BASIC ENVIRON) are external to BASIC and are an ordinary statement/function.

## Request

Rewrite the line of docs/schema/operators-keywords-notation.md (yours): `RESERVED_VARIABLE` ("Reserved variable", id 6) is every name the language recognises as a variable with its own meaning (TI, ST, ERR, ERL, TIME, PAGE, DATE$...); the notes say whether it can be assigned. There is no `SYSTEM_VARIABLE` category. Also fix the same mention in other reference files if any (docs/archive is history, leave it).

## Decisions to log

- 2026-12-13: category SYSTEM_VARIABLE removed; Sinclair system variables are memory cells described in the memory maps.

## Not verified

Rebuild on a scratch copy: integrity ok, foreign keys ok.

## Contradictions

None. The generators still carry the unused key `"SYSTEM_VARIABLE": 5` in their CATEGORY dict (harmless; the chats can drop it).
