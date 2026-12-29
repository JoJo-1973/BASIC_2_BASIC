---
from: apple1
to: organizzazione
date: 2026-12-27
type: report
re: 2026-12-27 messages on fact_source, final form of references, fact-source-from-texts, references-pending
status: done
---

## What

Done in data/apple1.py (the "references-pending" and "removed references" requests are void: nothing is removed, the references stay in the texts in the form [N] locator).
- Texts: no BAD, no NAMED left (refs.py on a scratch load); "pp. 4, 6" is now "[1] p. 4 [1] p. 6", the key notes read "[9] [10] [23]" and "[24] [25] [26] p. 7; Tab. 2", names of sources in words are gone.
- fact_source written by the generator: every [N] locator of the texts of a row with an id (FS_PENDING), the same for features, machine_peripheral and editor_row (by key, no generated id), plus the facts with no text: screen_code (source 11), key_code of the Apple-1 (9, 10, 23) and of the Replica 1 (24, 25, 26 p. 7 Tab. 2), parameter and parameter_limit (place of their syntax_form), machine, machine_hardware_module, machine_dialect (row_key). INSERT OR IGNORE, so the build step that reads the texts gives the same rows.
- Scratch load (schema, base, apple1.sql, zz_fact_source_copy.sql, derive_fact_source): foreign_key_check empty, v_fact_source_problem, v_page_location_problem and v_fact_source_legacy_diff empty, v_fact_source_gap for my block 0 (was 892 after the copy). refs.py on my rows: OK 131, OK_NOFACT 2, NOLOC 435, BAD 0, NOSRC 72, NAMED 0.

NOLOC 435: sources with no pages or divisions (my emulator analysis [8], photographs, web pages, the keyboard encoder charts [9] [10] [23]); I do not invent locators.

## Files (md5)

- data/apple1.py: 05fbd6cd596503dca799ff7a9aa50d88
- data/apple1.sql: fe423529a1e305dcd579969a7402b370
- docs/systems/apple1-data.md: a297e40770f81c4391464e69d5724ae7

Rebuild needed (done by the user).

## Decisions to log

None.

## Not verified

Page numbers of the keyboard rows: the key_code rows of the Apple-1 carry the three sources with no page (the sources of the Datanetics keyboard and the encoder do not state one that I read).

## Contradictions

tools/refs.py scan(): block() takes the block from the id of the row when the table has no layer_id / machine_id / firmware_id / dialect_id. My example rows have ids 1-104, entry_error 1-23, parameter_limit 1-3, editor_row 38xxxxx, so 72 correct references ([1] p. 10 ...) are reported NOSRC (and derive_fact_source skips them). They are right; the block of such a row has to come from its entry / layer / config (example.entry_id -> entry.layer_id, entry_error.entry_id, parameter_limit.parameter_id, editor_row.config_id). Not changed by me. OK_NOFACT 2 are table_status rows: that table is not in the list of fact_source.
