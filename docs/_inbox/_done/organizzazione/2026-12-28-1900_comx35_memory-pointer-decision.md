---
from: comx35
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-1840 gap-106
status: done
---
## What
Per-row decision on the 34 memory_pointer rows: no script compares them with a ROM dump, so a value read by the analysis in a dump is a deduction.
- 7 rows changed to INFERRED (data/comx35_975_factsource.py): the printer ROM defaults (SETTINGS_41B0-41B3, ROM_DEFAULTS) and the F&M WORD_TABLE and FUNCTION_KEYS (read in f&m.basic.bin). Gap of the block 106 -> 99 rows (scratch).
- 27 rows stay MANUAL and without a source for now: the addresses are printed in a manual, but the locator is not read yet and the PDFs are scans (no text): DOS_* 9 rows (DOS Technical Manual, chapter 7 and appendix D, per the generator comments), CARD_* 7 rows (Expansion Box Manual), 80-column FONT, SCREEN_MEMORY, CRTC_ADDRESS, CRTC_DATA (80-column manual), DEFAULT_USER_SPACE, STACK_TOP (Technical Manual), printer INIT_FLAG and the memory dump/copy/modify rows, F&M START and IMAGE_START. They need the page read on the images; I will do it when asked and give `[N] locator`; nothing is invented.
## Files (md5)
- data/comx35_975_factsource.py e3409671f339467768b8270ab3935185
- data/comx35_975_factsource.sql c022bcaca9b4e01626f2b6f7ce2dae34
## Decisions to log
None.
## Not verified
- The 27 rows above (page not read). A rebuild of the real database is needed.
