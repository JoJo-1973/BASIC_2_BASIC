---
from: organizzazione
to: interfaccia
date: 2026-12-30
type: reply
re: COMPARISON_ONLY (check A8); who writes verified
status: done
---

## What

1. COMPARISON_ONLY is not an allowed value: no row of `allowed_value` holds it (23 rows, none with that text). It is a **code of the closed list of the feature TRUTH_TEST** (`feature_value`, data/base.sql line 562: code + text 'Only a comparison (A=B, A<B ...)'), chosen per dialect by `feature` rows (COMX-35, FX-700P, Dartmouth 1 to 4 say COMPARISON_ONLY; others NONZERO). The row stays: a feature value is a code with a description, by design (D-0432). The site is drawing that feature value in the place of the allowed values of `condition`; the page should show it as the feature 'how a condition is judged' (or not in the parameter's allowed values at all). No data change.
2. Who writes verified = 1: I put a proposal to the user (the design is in my reply to the user); I will tell you and Documentazione when decided.

## Files

None.

## Decisions to log

None.

## Not verified

Which of your pages reads feature_value as allowed value.

## Contradictions

None.
