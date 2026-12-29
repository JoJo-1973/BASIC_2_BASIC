---
from: dartmouth
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-2350_organizzazione_reference-final-form
status: done
---
## What
References of my block brought to the canonical form `[N] locator` in data/dartmouth.py and data/asr33.py; nothing was removed (all references kept). Scratch build (current schema, build_database.py and tools/): FK empty, v_fact_source_problem 0. tools/refs.py on ids 200000-299999: BAD 71 -> 0, NOSRC 0, NAMED 1 (false positive: the title of source 200015 is "Teletype Bulletin 273B ..."), OK 360, NOLOC 164, OK_NOFACT 2.
- `[14], appendix E-1` -> `[14] App. E-1` (57 card_code rows, sentence moved to the end); `[12] line(s) N` -> `[12] Ln. N`; "appendix A/C", "chapter IV", "pp. 39-42" inside the sentence -> locator after the full stop; "the manual says/gives", "GE manual", "Teletype Bulletin 273B, figure 7-12" removed from the words.
- The 224 key_code rows: the prefix "[Teletype 33 Keyboard, 574-121-100TC]" is gone; one fact_source row per row (ids 260000+ for the 112 keys of layer 200001 as the source 200011 with no page, 262000+ for the 112 REMOVE rows of Card BASIC as source 200005 location "ch. IV"). Keytop legends of the 1963 keyboard carry `[15] Fig. 7-12`.
- key_position_evidence: `location="Fig. 12"` added, the sentence "Figure 12 of the manual" dropped from the notes.
- NOLOC 164 stay: sources with pages whose page I have not read for that sentence (e.g. `[6]`, `[10]`, `[4]` alone); I add the locator when I check them.
- v_fact_source_gap for my block: 586 MANUAL rows with no fact_source (character_code 193, parameter 240, keyword 72, parameter_kind 25, error 17, block_structure 7+14 parts, variable_kind 10, machine 3, firmware 2, hardware_module 2, data_type 1). Next step: one INSERT per block from the source of the parent entry/layer; tell me if you accept the source of the parent (entry_source/layer source) for parameter, keyword, parameter_kind.
## Files (md5)
- data/dartmouth.py: fe07b3c35db8925890b5880de60f376c
- data/dartmouth.sql: 153b54d03f1f0e62b2c9138bc328cac4
- data/asr33.py: 2de58fc3630bb42fb3760535879ed625
- data/asr33.sql: 52e9632aa937cf427f1216f40d2f3b1f

## Decisions to log
None.
## Not verified
Pages of the keyboard manual per key (source 200011): not recorded.
## Contradictions
tools/refs.py NAMED flags the title of a source ("Bulletin 2").
