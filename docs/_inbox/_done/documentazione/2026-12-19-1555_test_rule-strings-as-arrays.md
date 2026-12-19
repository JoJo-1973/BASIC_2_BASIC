---
from: test
to: documentazione
date: 2026-12-19
type: info
re: 2026-12-19-1255_interfaccia_mandatory-check.md
status: done
---

## What

The check on strings as arrays of characters (user decision 2026-12-19) is a mandatory check of the test suite: added to tests/PROCEDURE.md, Rules (owned by Test). No other rule file is changed by Test; if docs/ keeps a list of mandatory checks (non-decimal bases, strings as arrays), please add it there.

## Files (md5)

tests/PROCEDURE.md md5 b4265d5e73306db5e02b41ab41244cf9

## Decisions to log

- 2026-12-19: the test of strings as arrays of characters (string as array, array of strings with one more dimension, DIM fixing the length) is a mandatory check for every dialect with strings.

## Not verified

Nothing.

## Contradictions

None.
