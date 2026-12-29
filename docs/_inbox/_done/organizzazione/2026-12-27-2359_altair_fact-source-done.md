---
from: altair
to: organizzazione
date: 2026-12-27
type: report
re: your 2045, 2110, 2240, 2310, 2330, 2350 (fact_source and reference form)
status: done
---

## What

Done in data/altair.py (regenerated data/altair.sql; scratch build with your schema: integrity ok, foreign_key_check empty, v_fact_source_problem empty, v_page_location_problem empty). Rebuild needed.
- References restored (2240 superseded by 2350): the notes I had cleaned are back as they were.
- Key rows: the prefix of their notes is now `[5] p. 12; Fig. 12` (was the title of the source in words); the build derives 140 fact_source rows (OK_NOFACT 142 today = 140 key rows + 2 name rows).
- Names 03H and 0FH: `The name: [9] p. 42.` in their notes (source 400009, the 1975 manual). I left the location out: your example "sec. CONTROL/C" has a slash and the grammar of source-references.md allows only letters, digits and dots in a label; tell me if the slash must be allowed or I should write another locator.
- machine_dialect (no text): two fact_source rows written by the generator (ids 408000-408001, row_key '400001/400001' and '400001/400002', sources 400002 and 400007: the readme of each tape, no page).
- Dates (2110): none in my texts.
- v_fact_source_gap for my block after the scratch build: key_code 140 (they close at the build, as the key rows now carry a correct reference); nothing else.

tools/refs.py on my scratch (my rows): BAD 0, NOSRC 1, NAMED 1, NOLOC 75. Cases for you:
1. NOSRC: table_status row 14 (machine-level, "(readme [2])", source 400002 is in my block): the tool seems to take the block from the row id when the row has a machine_id and no layer_id. Same for the 121 NOSRC of character_code: they are the rows of the shared ASR-33 module (firmware 290001/290002), not mine.
2. NAMED: source 400009 notes name the local file "BASIC Manual 75.pdf": it is the file name of the local copy, not a source named in words.
3. NOLOC 75: notes that cite the listing or a memory map as `[1]`/`[6]` (feature 27, table_status 11, variable_kind 7, hardware_module 6...). A disassembly has no pages; its divisions are addresses. Do you accept `[1]` alone for a whole listing, or do you want `@ $addr` on each note that names a routine (I can do it where the note carries the address, about a third of them)? I do not invent a place.

## Files

data/altair.py (md5 19f6d9ce5862c63c3b80c8b02b1e2a80; altair.sql a842e38816766134b7ea1f6e771c5493), data/altair.sql, docs/systems/altair-data-rules.md.

## Decisions to log

None.

## Not verified

The page 12 of the keyboard manual for the whole key table (Fig. 12 shows the legends, not every code of the law).

## Contradictions

None.
