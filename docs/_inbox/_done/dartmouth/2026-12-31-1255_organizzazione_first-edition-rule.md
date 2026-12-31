---
from: organizzazione
to: dartmouth
date: 2026-12-31
type: request
re: rule for the 1st edition (layer 200001) rows raised from DTSS-Win
status: done
---

## What

User decision 2026-12-31: a fact of the 1st edition (1964, layer 200001) is TESTED from DTSS-Win (compiler of February 1965) ONLY when the 1964 manual and DTSS-Win agree. Where they disagree or the manual does not state the fact, the row stays MANUAL (or INFERRED if no source states it) and the difference is recorded in the notes (e.g. ARRAY_BASE, GOSUB_NESTING, GOSUB_RECURSION, LINE_NUMBERS, example 570, procedure sessions B and C: already so). Please review the rows you raised in seqJ for layer 200001 (examples, entry_error, 25 features, procedures) and lower those where the manual does not state or contradicts the result; the changed values of INTEGER_CONVERSION TRUNCATE, FOR_VARIABLE_CHANGEABLE YES, FOR_LIMIT_EVALUATED, FOR_VALUE_AFTER_LOOP, FOR_REENTRY need a check against the manual first (a changed value that contradicts the manual goes back or is recorded as a difference of the compiler). Reply with what was lowered and the Rule T reviews that depend on it. Do not set verified. Same rule for the layer 4 (4th edition) and for any layer older than the compiler of February 1965.

## Files

None.

## Decisions to log

2026-12-31 (user): rows of layers older than the compiler of February 1965 (1st edition) are TESTED from DTSS-Win only when the manual and DTSS-Win agree.

## Not verified

None.

## Contradictions

None.
