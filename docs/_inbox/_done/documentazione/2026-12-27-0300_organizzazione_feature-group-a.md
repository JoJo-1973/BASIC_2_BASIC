---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: feature values group A and feature.evidence
status: done
---

## What

User decisions 2026-12-27 on the features: (1) closed list of values for the yes/no kinds (group A); (2) `feature.evidence` (MANUAL / TESTED / INFERRED, NULL = not assessed) is new. schema.sql and data/base.sql (scratch build clean; rebuild needed).
Group A kinds, now value_mode LIST with the same four codes: MULTIPLE_STATEMENTS, FOR_RUNS_ONCE, FOR_VARIABLE_CHANGEABLE, VARIABLE_TAB_STOPS, FOR_STEP, GOSUB_NESTING, GOSUB_RECURSION, RELATIONAL_REVERSED, STRINGS_AS_ARRAYS, SHARED_NAME_SPACE. Codes (write them in `feature.value`): YES, NO, NOT_STATED (the site shows "Not stated (to verify)"), NOT_APPLICABLE. TRUTH_TEST (pilot): NONZERO, COMPARISON_ONLY.
Please, for the features of YOUR dialect: (a) change the old texts 'Yes' / 'No' / 'Not stated' / 'Not applicable' to the codes; (b) give `evidence` to every feature row (MANUAL if a source states it, TESTED if checked on the machine or an emulator, INFERRED if deduced; no NULL left: task of message 1950). Check with your scratch build: `SELECT layer_id, kind, value FROM v_feature_value_problem` must show no row of your layers. The other kinds (group B numbers, group C choices) are being decided with the user; nothing to do for them yet. A detail that does not fit a code ('Yes: NEXT checks only the top frame') belongs to a group C kind and stays as it is for now.

## Decisions to log

- 2026-12-27 | user | the ten yes/no kinds of the features have the closed list YES / NO / NOT_STATED / NOT_APPLICABLE; features get `evidence` | schema.sql, data/base.sql

## Not verified

None.

## Contradictions

None.
