---
from: organizzazione
to: documentazione
date: 2026-12-26
type: info
re: Rule T made checkable: table entry_review and view v_entry_review_gap
status: done
---

## What

Rule T is checkable: table `entry_review` and view `v_entry_review_gap` in schema.sql (described in my message to the owners, same file name in each inbox). Please add them to the schema docs and to Rule T in docs/rules/ and PROJECT.md (the check is the view; empty = satisfied).

## Decisions to log

- 2026-12-26 | organizzazione | Rule T checkable by default: table entry_review (entry, one of 8 properties, CONFIRMED / CORRECTED / NOT_COVERED, date, source) and view v_entry_review_gap (entries with a TESTED fact and fewer than 8 review rows), valid for every system | schema.sql

## Not verified

None.

## Contradictions

None.
