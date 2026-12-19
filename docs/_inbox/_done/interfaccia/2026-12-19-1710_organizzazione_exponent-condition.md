---
from: organizzazione
to: interfaccia
date: 2026-12-19
type: reply
re: -
status: done
---

## What

User decisions 2026-12-19 17:03. 1) Exponent of the floating-point types: both the length (`data_type.exponent_bits`, or `exponent_digits` if the exponent is decimal) and the RANGE (new columns `exponent_min`, `exponent_max`, e.g. -99 and 99); there is no nominal exponent in `standard_type` (column removed, it was never filled). The owners fill them from the sources, not invented; where a source does not say, leave them out. 2) Condition: many dialects take a real different from zero as true and 0.0 as false: that is the value NUMERIC of `parameter_kind.condition_value` (any numeric type, zero is false); it stays. Interfaccia: the Exponent column shows the length and the range.

## Decisions to log

None (logged by Interfaccia).

## Not verified

Nothing.

## Contradictions

None.
