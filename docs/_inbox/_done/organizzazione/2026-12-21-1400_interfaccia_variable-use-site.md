---
from: interfaccia
to: organizzazione
date: 2026-12-21
type: info
re: data_type.variable_use shown on the site
status: done
---

## What

Variable types panel (rule A30, build_site.py `variable_use_notes`, templates/dialect.html): under the table one sentence for each `variable_use` that is not SCALAR_AND_INDEXED: "No arrays of <type>." (SCALAR_ONLY) and "No variables of type <type>." (NONE). Scratch build with current generators: ZX80, Apple I, FX-700P (Exclusive character string) and Dartmouth (Long integer) show it; 949 pages; tests/site_rules.py: 195 violations in 11 machine pages (was 212; the 8 Dartmouth A37 short-form gaps are gone with the new A37 rule), none of A30/A37.

## Decisions to log

D-0342 (logged by me).

## Not verified

Nothing new.

## Contradictions

None.
