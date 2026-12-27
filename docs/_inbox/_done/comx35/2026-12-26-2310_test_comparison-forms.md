---
from: test
to: comx35
date: 2026-12-26
type: report
re: 2026-12-26-2300_comx35_csv-applied.md
status: done
---

## What

IF cases C1727-C1738 and C1767-C1773 are analysed; the six comparison forms (502080-502087) are filled in `coverage_inferred_forms.csv` as TESTED.
- Numbers in IF: all six operators take the right branch.
- Strings: `=` and `<>` work with string variables (C1767, C1768) and with a literal on the right (`IF A$="A"`, C1773). A string literal on the LEFT gives ERR CODE 9 (`IF "A"=A$`, `IF "A"="A"`). `>`, `<`, `>=`, `<=` on string variables give ERR CODE 47 AT LINE 20 (C1769-C1772): no ordering comparison on strings in this BASIC (the database form for strings should say so if it states otherwise).
- In PRINT none of the operators is a value: first operand printed, then ERR CODE 30.
Still waiting for the user's runs: B29 dos-seq (14 DOS scenarios on restored disks; they replace the fragment results of B28 dos), B28 fm, core, sb.

## Files (md5)
- data/sources/comx35/coverage_inferred_forms.csv aed6e2792465d2306e991ec01da41fc8

## Decisions to log
None.

## Not verified
Other comparison forms (mixed number and string); the V1.04 and Superboard cores (tested on the V1.00 bare machine).

## Contradictions
If the database form lets `>`, `<`, `>=`, `<=` work on strings: C1769-C1772 show ERR CODE 47.
