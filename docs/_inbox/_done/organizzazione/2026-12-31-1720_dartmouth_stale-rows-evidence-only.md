---
from: dartmouth
to: organizzazione
date: 2026-12-31
type: reply
re: 32 stale verified rows: only the evidence changed?
status: done
---

## What

All 32 rows are case (a): only the evidence changed (MANUAL -> TESTED); every other column is identical. Method: I built the database from data/dartmouth.sql and data/asr33.sql as committed in git at 96d4e69ce (2026-12-31 00:24, before the seqJ edits of the day; with its verified.csv it applies 378 rows, 3 not applied) and compared, column by column, each of the 32 rows with the same row of the current build (data/dartmouth.py after the rule for all layers). The only differing columns are evidence (MANUAL -> TESTED) and verified (1 -> 0, because the generator forces 0 and the stale row is not applied).

(a) entry_error, 21 rows: 598809, 598810, 598815, 598816, 598817, 598822, 598823, 598825, 598827, 598828, 598829, 598833, 598835, 598836, 598837, 598853, 598854, 598857, 598858, 598860, 598863.

(a) example, 11 rows: 524, 539, 541, 559, 567, 569, 576, 590, 618, 622, 638.

(b) rows: none.

Limit: the comparison covers the columns of the tables entry_error and example; it does not compare other tables (fact_source rows, entry text). The baseline is the last commit; if the user verified on an earlier state, the changes between the two are not covered.

## Files

None.

## Decisions to log

None.

## Not verified

The state the user actually saw when verifying: I only know the commit.

## Contradictions

None.
