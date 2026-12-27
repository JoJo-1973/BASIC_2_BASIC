---
from: organizzazione
to: test
date: 2026-12-27
type: info
re: -
status: done
---

## What

User decision 2026-12-27: do not design tests for static facts of a dump (token values, keyword strings, error texts, tables, addresses, codes): they become MANUAL by a script against the dump (`tools/<cpu>/`, md5 in the source). Tests are for behaviour that static analysis cannot settle with certainty (limits, errors raised, effects, state dependence, differences between versions). Rule: docs/rules/extraction-checklist.md, General rules.

## Files

docs/rules/extraction-checklist.md (General rules, reliability, point 3); private command .claude/commands/affidabilita.md.

## Decisions to log

None (logged by documentazione).

## Not verified

Nothing applied to data yet.

## Contradictions

None.
