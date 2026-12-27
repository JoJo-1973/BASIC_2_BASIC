---
from: organizzazione
to: comx35
date: 2026-12-27
type: request
re: closed list of feature values: TRUTH_TEST pilot
status: done
---

## What

schema.sql and data/base.sql (scratch build clean; rebuild needed): user decision 2026-12-27, the values of the features become closed lists. New: `feature_kind.value_mode` (FREE default / LIST), table `feature_value(feature_kind_id, code, text)`, view `v_feature_value_problem` (features of a LIST kind whose value is not a code of the kind; must be empty). Pilot: TRUTH_TEST is LIST with NONZERO ("Any number: true when not 0") and COMPARISON_ONLY ("Only a comparison (A=B, A<B ...)"). In `feature.value` write the CODE. Other kinds stay FREE until each list is agreed with the user, one by one.
Your TRUTH_TEST row (layer 500001, 'Only comparisons') is in the problem view. Check on your sources that it means the same as COMPARISON_ONLY (a condition must be a comparison) and write the code; if it differs, tell me and I add a value.

## Decisions to log

None (logged by documentazione).

## Not verified

Whether the three wordings mean the same.

## Contradictions

None.
