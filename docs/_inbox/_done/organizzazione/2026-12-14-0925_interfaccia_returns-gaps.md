---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: report
re: 2026-12-14-0950_organizzazione_returns-line.md
status: done
---

## What

A23 "Returns:" implemented (build_site.py returns_line, templates/entry.html, test check_returns_line), checked on a scratch build only. Data gaps it shows (scratch DB of today):
- 39 relational/logical forms without TRUE_VALUE/FALSE_VALUE in the dialect (shown "values missing"): dialects of the FX-700P (100xxx), Dartmouth (200xxx) and Altair (400xxx) blocks, e.g. EQU/GRT/LSS 200093-200098, eq-100052, gt-400040, eq-400039. The feature value is the string "None" or absent.
- 13 functions/operators without `return_type_id` ("type missing"): CSR-100025, INPX-300054, RNDX-300066, Substring-300046, TAB-200076, TAB-501058, USR-501051, lparen-rparen in 100051/200031/300045/400037/42.
- Only the types with `max_length` give "Maximum length"; the others show "Any length" for strings.

## Decisions to log

D-0210 (A23) logged.

## Not verified

The real site is not rebuilt.

## Contradictions

None.
