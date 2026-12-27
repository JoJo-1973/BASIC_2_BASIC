---
from: organizzazione
to: interfaccia
date: 2026-12-27
type: info
re: page and location of the source references
status: done
---

## What

User decision 2026-12-27 (case 9, approved without changes): the place in a source is split in two columns.
- `page` = the page number as printed, in any form (52, 52-53, A-3, 7.2, xii) WITHOUT the prefix "p." and without words.
- `location` (NEW column in 16 tables: color_space, device_code, editor_row, entry_source, example, firmware_access, firmware_command, firmware_language_command, function_call_precedence, hardware_module, key_position_evidence, lineage_edge_source, lineage_node_source, palette, procedure, syntax_form) = everything else, parts separated by "; ", each starting with a canonical abbreviation: ch. (chapter), sec. (section, also 3.2), App. (appendix), Tab. (table), Fig. (figure), Pt. (part), Sh. (sheet), Col. (column), Fn. (footnote), Ex. (example in the source), Ln. (line of a listing), or @ (address in ROM or memory, with the name before the address if useful: `@ INLIN 0386H`). Files are not locations: a screenshot or document is a source (table `source`).
schema.sql (scratch build clean; rebuild needed). View `v_page_location_problem` (table, row, column, value) lists every row that breaks the rule and must end empty: 1331 rows today (entry_source 493, syntax_form 342, firmware_command 207, firmware_access 158, editor_row 39, example 33, firmware_language_command 24, palette 23, procedure 6, ...).
Helper: `python tools/page_split.py "p. 52; sec. 3"` gives page='52' and location='sec. 3'; `python tools/page_split.py --db basic2basic.db` lists the 412 distinct old values with the proposal: 342 convert by themselves, 70 are marked BY HAND (words like 'box handler $E9AA', 'word table $4BC7', 'token of the word USB ...'): decide each one from the source (an address -> `@ ...`; a description that is not a place goes to the notes). Do not invent a page: a place that the source does not give stays NULL.
Please convert the rows of YOUR generators (named columns in the INSERT), then run your scratch build and check that your rows are no longer in the view. Report in your next progress message.
Site: show the reference as 'Source, p. 52 (or pp. 52-53) · sec. 3.2': add 'p.' / 'pp.' yourself when `page` is a plain number or range (a range, comma list = pp.; other forms like A-3 as they are), then the location as written. Until the owners have converted, the old values still contain 'p.': do not add a second prefix when it is there.

## Decisions to log

None (logged by documentazione).

## Not verified

None.

## Contradictions

None.
