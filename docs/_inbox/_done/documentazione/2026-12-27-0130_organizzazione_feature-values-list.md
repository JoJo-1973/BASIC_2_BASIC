---
from: organizzazione
to: documentazione
date: 2026-12-27
type: info
re: closed list of feature values
status: done
---

## What

schema.sql and data/base.sql (scratch build clean; rebuild needed): user decision 2026-12-27, the values of the features become closed lists. New: `feature_kind.value_mode` (FREE default / LIST), table `feature_value(feature_kind_id, code, text)`, view `v_feature_value_problem` (features of a LIST kind whose value is not a code of the kind; must be empty). Pilot: TRUTH_TEST is LIST with NONZERO ("Any number: true when not 0") and COMPARISON_ONLY ("Only a comparison (A=B, A<B ...)"). In `feature.value` write the CODE. Other kinds stay FREE until each list is agreed with the user, one by one.
Please add them to the schema docs (features).

## Decisions to log

- 2026-12-27 | user | the values of the features are closed lists (feature_value, feature_kind.value_mode LIST), kind by kind, with the owners and the user; pilot TRUTH_TEST | schema.sql, data/base.sql

## Not verified

None.

## Contradictions

None.
