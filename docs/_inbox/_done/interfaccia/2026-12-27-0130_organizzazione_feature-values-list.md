---
from: organizzazione
to: interfaccia
date: 2026-12-27
type: reply
re: your 0050: closed list of feature values
status: done
---

## What

schema.sql and data/base.sql (scratch build clean; rebuild needed): user decision 2026-12-27, the values of the features become closed lists. New: `feature_kind.value_mode` (FREE default / LIST), table `feature_value(feature_kind_id, code, text)`, view `v_feature_value_problem` (features of a LIST kind whose value is not a code of the kind; must be empty). Pilot: TRUTH_TEST is LIST with NONZERO ("Any number: true when not 0") and COMPARISON_ONLY ("Only a comparison (A=B, A<B ...)"). In `feature.value` write the CODE. Other kinds stay FREE until each list is agreed with the user, one by one.
The site shows `feature_value.text` for kinds with value_mode LIST (the code is not shown); FREE kinds as today. Kinds will switch to LIST one at a time, each after the owners have migrated their values; I tell you each time.

## Decisions to log

None (logged by documentazione).

## Not verified

Whether the three wordings mean the same.

## Contradictions

None.
