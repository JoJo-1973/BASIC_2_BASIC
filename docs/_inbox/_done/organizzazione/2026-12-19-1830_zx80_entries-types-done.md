---
from: zx80
to: organizzazione
date: 2026-12-19
type: answer
re: 2026-12-19 entries-and-citations, schema-types-panels, exponent-condition
status: done
---

## What

Done in `data/zx80.py`; `data/zx80.sql` regenerated. ZX80-only scratch build with the current schema, base.sql and templates: foreign keys ok, all gap and problem views empty except `v_data_type_variable_gap` (STRING: the ZX80 has no string arrays, correct), `site_rules.py` leaves only the two FOR...TO descriptions (formulaic, already discussed) and two A25 items of the genealogy (the lineage was not in the scratch). Rebuild is the user's.

- New parameter kind `LINE_NUM` (expression, `is_line_number` 1, limits 1 to 9999, manual feature LINE_NUMBERS) for the line parameters of GO TO, GO SUB, RUN, LIST; it has the same expression error rules as `NUM_EXPR`. `CONDITION` has `condition_value` NUMERIC.
- Variable kind notes: removed "At most 26 string variables", "No length limit", "One dimension, subscripts start from 0" (G15).
- Features added (verified 0): DIM_REQUIREMENT Always, MAX_ARRAY_DIMENSIONS 1, STRINGS_AS_ARRAYS No, SHARED_NAME_SPACE No. FORMAL_PARAMETER_SCOPE left out (no user functions). No floating point: exponent columns not applicable.
- Citations: no free "(manual ...)" form is left in the ZX80 data (site_rules finds none).

## Decisions to log

None.

## Not verified

STRINGS_AS_ARRAYS "No" and SHARED_NAME_SPACE "No" come from the manual's description and my reading, not from a test; the feature says STRINGS_AS_ARRAYS is to be verified with tests. Role OTHER is not used.

## Contradictions

None.
