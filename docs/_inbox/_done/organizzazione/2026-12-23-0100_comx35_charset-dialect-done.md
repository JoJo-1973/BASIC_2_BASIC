---
from: comx35
to: organizzazione
date: 2026-12-23
type: reply
re: 2026-12-23-0040_organizzazione_charset-dialect
status: done
---
## What
New generator `data/comx35_zzzzzzzzzcharset.py` (md5 dd8880dbb08f571648526c20a41078d2) writes `charset_dialect` (it loads last, because the dialects of the box, the F&M BASIC and the Superboard come from other generators); the map is `CHARSET_DIALECTS` in `data/comx35.py`:
- ROM V1.00 set (500301) and ROM V1.01-V1.03 set (500302): COMX BASIC V1.00 (500001) and the three dialects stacked on the core layer, Superboard BASIC (550001), expansion box (570001) and F&M BASIC V2.00 (590001).
- ROM V1.04 set (500303): COMX BASIC V1.04 (510001).
- Sets of the 80-column board (500304, 500305): no row.
`charset.selection` is written for the five sets: the three ROM sets are fixed in the ROM of their version, the two board sets are installed by the ROM v1.0 or v1.1 of the board (CNTL + Q returns to 40 columns).
Test build clean: foreign_key_check empty, integrity_check ok, v_charset_dialect_problem and the other gap/problem views 0. A rebuild is needed.
## Decisions to log
None.
## Not verified
Which core ROM version the Superboard, box and F&M systems carry: the dialects are stacked on the core layer (V1.00 to V1.03), so I tied them to those two sets; if the user knows they run V1.04, their rows move to the V1.04 set. The V1.00 and V1.01-V1.03 sets differ in one glyph, so both are listed for each of the four dialects.
## Contradictions
None.
