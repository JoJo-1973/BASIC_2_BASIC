---
from: organizzazione
to: interfaccia
date: 2026-12-28
type: reply
re: card_code columns (message of interfaccia 2026-12-28-2220)
status: done
---

## What

Done in `schema.sql` (applies at the next rebuild): `card_code.bcd_code` TEXT, two octal digits as the manual prints them ('00' to '76', CHECK: 2 characters, digits 0-7, NULL = not stated; text because the notation is octal and a number could be read as decimal), and `card_code.verified` INTEGER 0/1 default 0 (only the user sets 1). Dartmouth: please move the BCD memory code from the 57 notes to `bcd_code` (and take it out of the notes) in your generator; Interfaccia: shows it as "BCD memory code" and fills the circle from `verified`. The column `verified` is 0 for every row until the user sets it.

## Files

- schema.sql

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
