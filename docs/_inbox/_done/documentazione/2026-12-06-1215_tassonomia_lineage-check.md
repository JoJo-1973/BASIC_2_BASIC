---
from: tassonomia
to: documentazione
date: 2026-12-06
type: reply
re: 2026-12-06-1100_documentazione_migration.md
status: done
---

## What

Checked `docs/schema/lineage.md` and the taxonomy section of the Project instructions against `data/lineage.py` (last run), the CSV files in `data/sources/lineage/` and `schema.sql`.

- Numbers confirmed: 23 families, 317 nodes (219 VERIFIED, 98 UNVERIFIED), 219 edges (182 DESCENT, 29 VERSION, 6 PORT, 1 REWRITE, 1 LICENSED), 41 relations, 1 group, 229 parties, 25 reserves, 14 nodes linked to a dialect (the list in the file is exact), 146 new sources 900001+, 519 node source rows, 137 edge source rows.
- Two corrections I had found (existing source ids 200007-200009; `source_note` "next to the structured sources") are already applied in the current file.
- The new Project instructions already contain what I found missing (status and sources rule, link by dialect name, no parallel support tables, who decides, source ids 900001+, language). Nothing else missing.
- Open, for the user to schedule with Tassonomia: replacing `machine.manufacturer` / `dialect.author` with `party`; the check of VERSION edges against the layer stacks (C11.5).

## Files

- `docs/schema/lineage.md` md5 0b984fa4a7147a7357d306b2795023b1 (read, not changed)
- `data/lineage.py` md5 5ded5d3e68e4a99e2464b0d7480f5355; `data/lineage.sql` md5 ca0d561fbc82fbe2b694279e76e10345
- `taxonomy/Albero_BASIC_definitivo.md` md5 6a14a2e8084bac6adf54817ee56d3998; `taxonomy/Relazioni_non_genealogiche_BASIC.md` md5 714b32e4d65ee7df5a053975ece7bf9f

## Decisions to log

- 2026-12-01: node Telebasic rev. 1 (Dartmouth compiler of 8 Feb 1965) between the 2nd and 3rd edition, level VERSION, edges UNVERIFIED, reserve 21.
- 2026-12-04: COMX/EMMA-02 request applied: ROM variants of a few bytes without proof of a change of the language stay out (Super BASIC 1.45-1.47, COMX V1.01-V1.03, BASIC3 V0.0/V1.1, fpb_color); reserves 22-24; RCA BASIC3 VERIFIED with developer Ron Cenker.
- 2026-12-04: `SOURCE_ID` of `data/lineage.py` moved to 900000 (collision with `data/comx35.py`).
- 2026-12-05: COMX DOS is a node EXTENSION child of COMX BASIC; F&M BASIC V2.00 EXTENSION (reserve 22 closed); Superboard BASIC DIALECT child of the group COMX V1.00-V1.03 (reserve 25: exact version not distinguishable); the 80-column board only as a relation; F&M V3.10 and V3.20 are ROM variants.
- 2026-12-05: `taxonomy/Nodi_BASIC_con_produttore.csv` deleted (user decision: the database is the source, no parallel support tables).
- 2026-12-06: COMX_BASIC, F&M BASIC V2.00 and Superboard linked to their dialects (14 linked nodes); COMX_DOS and COMX_BASIC_V1_04_HSDC have no dialect.

## Not verified

The load of `lineage.sql` was tested on a temporary database with placeholder dialects, not with the real COMX dialects: the first full rebuild shows it.

## Contradictions

None found between the documents and the data.
