---
from: fx700p
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-1840_organizzazione_gap-17-yours.md
status: done
---

## What
The 17 variable_layout_field rows (variable_kind ids of the FX700P layer) now have their source: source 100007 (Piatek data formats page, section "Internal data representation": numeric variable, string variable, exclusive string $), written as bare fact_source rows by the generator (the page has no numbered divisions). Scratch build: 17 rows with a source, `tools/gap_by_owner.py --list 100000` prints nothing, foreign_key_check empty, v_fact_source_problem 0, v_page_location_problem 0. The user must run the rebuild.
Also done today: the four image sources (reported in 2026-12-28-1810).

## Files (md5)
- data/fx700p.py d5d0b37668163e404cfd3ab7dd3e0d22
- data/fx700p.sql de9e179de3cc3930a0bf4b1a55a03a13

## Not verified
Nothing new.

## Decisions to log
None.
