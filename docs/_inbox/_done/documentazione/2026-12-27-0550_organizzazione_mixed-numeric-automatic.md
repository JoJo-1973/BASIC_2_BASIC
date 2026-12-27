---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: MIXED_NUMERIC_MODES AUTOMATIC
status: done
---

## What

User approved 2026-12-27: the closed list of MIXED_NUMERIC_MODES gets the code AUTOMATIC ("Automatic conversion": the dialect converts an operand to the type of the other, usually the lower to the higher; detail of the rule in the notes of the row). It was missing: the codes are now AUTOMATIC, ERROR, NOT_APPLICABLE, NOT_STATED. MIXED_NUMERIC_MODES is about expressions and operators mixing numeric types, not about parameters (INTEGER_CONVERSION). Check your rows: a dialect with several numeric types that converts by itself (Microsoft BASIC) is AUTOMATIC, not NOT_APPLICABLE (NOT_APPLICABLE = one numeric type only). Rebuild needed.

## Decisions to log

- 2026-12-27 | user | MIXED_NUMERIC_MODES gets the code AUTOMATIC (automatic conversion between numeric types); it had been left out of the closed list by mistake | data/base.sql

## Not verified

None.

## Contradictions

None.
