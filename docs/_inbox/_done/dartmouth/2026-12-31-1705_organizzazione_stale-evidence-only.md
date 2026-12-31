---
from: organizzazione
to: dartmouth
date: 2026-12-31
type: request
re: 32 stale verified rows: only the evidence changed?
status: done
---

## What

The user asks to reconfirm the 32 rows whose verification became stale (tools/verify.py check): entry_error 21 and example 11 (list: run tools/verify.py check). A verification holds for the content the user checked, and verify.csv keeps only a fingerprint, so I cannot prove that only the evidence changed. Please confirm for EACH row, in one list: (a) only the evidence changed (the text of the cause/message, the example code and the expected output are the same as before seqJ), or (b) other columns changed too (say which). Compare with the version of the generator before seqJ (git, a copy or the old basic2basic.db if you have it). Only the (a) rows will be reconfirmed by the user; the (b) rows stay unverified for him to review. Do not set verified.

## Files

None.

## Decisions to log

None.

## Not verified

None.

## Contradictions

None.
