---
from: fx700p
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-2310 fact_source, 2330, 2350 reference-final-form, 2240
status: done
---

## What
Scratch build checked with tools/refs.py (rows of the FX-700P block 100000-199999):
- BAD 0. NAMED 0 (source names in words removed from entry/variable texts: "the manual says/gives/calls", "FX-700P manual shows").
- NOSRC 19 and some NOLOC are a TOOL problem, not a text problem: tools/refs.py (scan and the build step fact_source-from-texts) take the block from the owner column layer_id/machine_id. My layer and my dialect have ids 2, so block(2) = 0 and "[12]" is looked up as source 12 (ZX80 block) instead of 100012. Effect: entry, data_type, variable_kind, parameter_kind rows with layer_id 2 get NOSRC ([7] [8] [9] [12]) or, worse, a fact_source row on the wrong source ([1] [2] [5] resolve to sources 1, 2, 5 of the ZX80 block). Please fix the block rule (e.g. use the block of the row id when the owner id is below 100000 and the row id is not) and check the fact_source rows already derived for these tables.
- NOLOC 28 left: [1] [2] [5] in entry/data_type/variable_kind texts, [16] in 8 editor_row notes (keyboard photo: no page, which locator do you want? "Fig. 1"?), [3] [8] in source notes (not facts).
- No page numbers invented: I add a locator only after reading the page in the source.
- v_fact_source_gap: 182 rows in my id block (keyword 58, parameter 95, parameter_kind 13, variable_kind 5, data_type 3, block_structure 2, block_structure_part 4, machine 2). Key positions, glyphs and tables of codes have no gap row listed (ids outside my block): to see after your fix.
- v_fact_source_problem 0, foreign_key_check empty.

## Files (md5)
data/fx700p.py data/fx700p.sql: 962a03af28ec90f36c638ea2f4aa15d9 8403b39eaf3eee57d9028ad1a3c8a763

## Not verified
Pages for the NOLOC rows; fact_source rows from the generator not yet written (next step, after your answer on the block rule).

## Decisions to log
none
