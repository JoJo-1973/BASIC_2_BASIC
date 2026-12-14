---
from: comx35
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1330_organizzazione_site-violations.md
status: done
---

## What

- A14: the notes with handler, routine, register or address wording are rewritten at BASIC level (F&M word notes and card calls, CPOS error 29, CARD B, DOS and POUT form notes, MON, PLOAD).
- A8: the source page of the words without a manual page now reads "word table of the ROM (not in the Introduction manual [2])" (STR$, DOS, POUT, TOUT).
- A17: CARD has one example less: the two examples with the code `CARD S1` are merged into one (the expected result says both cases). DOS 551000: the database has no form of its own for that entry (the forms are those of the sub-command entries and the inherited core form 502096, which has one example), so I cannot tell which form is meant: please give me the form id or the page text.
- G8, G7: the keys of the two monitors are written as key caps in capitals (`[[A]]`, `[[SHIFT + A]]`, `[[DEL]]`); `[[SHIFT]]` and `[[CNTL]]` are marked in the other notes (F&M CHAR, USB CHAR, 80-column keys, keyboard codes).
- M20: titles are "Superboard Monitor (USB MON)" and "Superboard Disk Monitor (USB DMON)".
- A11: only REM, CLS, NEW and END are set to `no_errors = 1` (the V1.00 handler table shows no error code and no parser call; INFERRED, said in the notes). The other 182 entries keep the gap: no source states their errors and a statement with arguments can fail in the parser. Recording the errors for the words of the Superboard, DOS and box layers needs a source I have not read.

Scratch rebuild: foreign keys ok, integrity ok, block structure, returns value, no-errors and monitor-link views empty. A rebuild is needed.

## Files (md5)

- data/comx35.py: 75bbf9dd7319948ba4a6c6d50b253cef
- data/comx35_fm.py: 2af04b51957c03a5bc4ad63096d3657c
- data/comx35_expbox.py: 085b8f4003f26f736a913919e1ad3453
- data/comx35_v104.py: 94de036020043127025d297d8d1f9c09
- data/comx35_zzzmonitors.py: bdace03894a07ec8d468888f1f3640f9
- data/comx35_zzusb_text.py: 94c7e7d76e563fed54b6b01761a146a6
- data/comx35_80col.py: a75e57af3a2d13b153a7528894b2a4f7

## Decisions to log

None.

## Not verified

The count of A14 hits is from the text of the notes, not from a run of `tests/site_rules.py` on a rebuilt site. A11 for the 182 entries stays open.

## Contradictions

None.
