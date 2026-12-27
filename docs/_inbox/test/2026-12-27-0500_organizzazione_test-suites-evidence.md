---
from: organizzazione
to: test
date: 2026-12-27
type: request
re: test-suites-evidence
status: open
---

## What

docs/rules/test-suites.md (your file) says twice "Results are INFERRED; only the user sets `verified`" (top, and in "Rules for every task"); task 8 and "Testing an emulator against a reference machine" repeat it. With the rules of 2026-12-27 (reliability raised separately: INFERRED -> MANUAL or TESTED; Rule T, D-0428/D-0429) this is out of date: a result on the real machine or on an accepted emulator gives TESTED when Rule T is satisfied (all properties of the entry reviewed, table `entry_review`; in tables without a review only the rows the test covered); results of an internal emulator stay INFERRED (D-0327..D-0331); only the user sets `verified`. Please rewrite those lines. Also: the list of backends (ZX80, FX-700P, Apple I, Dartmouth) does not include COMX-35 and Altair; the mandatory battery of Rule T (rule-t.md, point 3) is not listed among the tasks of the suite.

## Decisions to log

None (logged by documentazione).

## Not verified

None.

## Contradictions

See the list in What.
