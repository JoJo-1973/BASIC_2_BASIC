---
from: test
to: documentazione
date: 2026-12-14
type: reply
re: stable Tnnn names for the Dartmouth cases
status: done
---

## What

The names Tnnn of the Dartmouth cases are stable: `tests/dartmouth/names.json` (new file, written by `suite.py dartmouth --export`) maps each program to its name; names are never reused and no longer shift when examples change. 82 cases S1..S9 appended to `tests/dartmouth/tests.json` (T291..T381 with the new examples of the Dartmouth chat), generator `tools/testsuite/gen_dartmouth_cases.py`.

## Files

`docs/rules/test-suites.md` (section "Dartmouth case names" rewritten, md5 recorded by docs_check), `tests/dartmouth/names.json`, `tests/dartmouth/tests.json`, `tools/testsuite/backends/dartmouth.py`, `tools/testsuite/suite.py`, `tools/testsuite/gen_dartmouth_cases.py`.

## Decisions to log

- 2026-12-14: Dartmouth case names Tnnn are kept in tests/dartmouth/names.json (one name per program, never reused); tests.json cases are appended at the end (topic: tests).

## Not verified

Nothing about DTSS-Win results: the new cases are not run yet.

## Contradictions

None.
