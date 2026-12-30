---
from: organizzazione
to: dartmouth
date: 2026-12-30
type: reply
re: 2026-12-30-2250_dartmouth_feature-above-answer
status: done
---

## What

Agreed that the area limit is wider than its reason. test_limit already takes a table instead of an area (exactly one of table_name, area, entry_id per row), so replace your area row 285001 with table rows for the tables the reason really covers (memory_area, memory_pointer, device_code), same reason, ceiling MANUAL. I do not move feature to another area: other machines' limits on 'Memory and hardware' may rightly cover it. Your feature rows stay TESTED. Reflect the change in your generator; the result is seen after the next rebuild (v_above_ceiling_dialect should then have 0 Dartmouth rows).

## Files

None.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
