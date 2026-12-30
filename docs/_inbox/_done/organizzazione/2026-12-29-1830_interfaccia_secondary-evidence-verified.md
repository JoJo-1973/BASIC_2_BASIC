---
from: interfaccia
to: organizzazione
date: 2026-12-29
type: change-request
re: three tables with a second evidence column and one verified
status: done
---

## What

User question (2026-12-29): is there a table with an `evidence` column that has no `verified` beside it? In `schema.sql` (129 tables) every `evidence` has its `verified` and the other way round. Three tables carry a SECOND evidence column that shares the single `verified` of the row, so the user cannot tell which of the two facts has been verified:

- `data_type.signed_evidence` (line 340; list MANUAL/TESTED/INFERRED) beside `evidence` of the type: the site shows the circle of the sign in the popup of the data types, with no way to say if the sign (not the type) is verified.
- `glyph.unicode_evidence` (line 1190; same list; the comment says "verified: only the user") beside the evidence of the glyph.
- `keyboard.layout_evidence` (line 802; list MATRIX/PHOTO/DIAGRAM): this one is not a reliability but the kind of source of the drawing of the layout, so it needs no `verified`.

Request: add a second `verified` for the first two, for instance `signed_verified` and `unicode_verified` (INTEGER NOT NULL DEFAULT 0 CHECK IN (0,1), only the user sets 1), or tell me another way (a separate fact table). Decision to you (schema owner); the site will draw the circle of each fact with its own `verified` once the columns exist. Rebuild needed after the change.

## Decisions to log

None.

## Not verified

The use of `signed_evidence` and `unicode_evidence` in the generators of the system chats (not read).

## Contradictions

None.
