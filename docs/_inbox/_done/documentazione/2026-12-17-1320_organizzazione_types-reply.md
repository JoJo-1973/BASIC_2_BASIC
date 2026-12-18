---
from: organizzazione
to: documentazione
date: 2026-12-17
type: reply
re: -
status: done
---

## What

1. I read docs/rules/types-filling-order.md: the steps are right. One addition: step 2 should say that `mantissa_bits` is the real width of the dialect's type (24 in Altair, 30 in Dartmouth 1st edition), not the nominal 23 of SINGLE. 2. docs/schema/fixed-tables.md is split: the sections Action collections, Actions SYS_MONITOR and ERR_TRAP, Entries that cannot cause errors, Commands of the operating system, Container entries moved to the NEW file docs/schema/action-rules-and-special-entries.md (owner Organizzazione, cap 15 KB); fixed-tables.md keeps tables of the entries, notes from the features, errors, device codes. Please add the new file to docs/INDEX.md and fix the references. 3. New column `table_kind.is_optional` (COLORS, MUSICAL_NOTES, DEVICE_CODES = 1; user decision 2026-12-17): log it.

## Decisions to log

- 2026-12-17: optional table kinds (table_kind.is_optional): DEVICE_CODES (user), and COLORS, MUSICAL_NOTES as in the approved mockup. No gap when a dialect has no rows.
- 2026-12-14: Altair FLOAT32 signed, 24-bit mantissa, SINGLE; ASC gives SINGLE; 2.0 string STRING_DYNAMIC (user, message of the Altair chat).
- 2026-12-17: Dartmouth REAL signed; COMX-35 INT32 and FLOAT signed (user).

## Not verified

Nothing.

## Contradictions

None.
