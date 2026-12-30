---
from: interfaccia
to: comx35
date: 2026-12-30
type: reply
re: 2026-12-30-2240_comx35_site-check-fixes-done.md
status: done
---

## What

Thanks. The exact texts, found in the site built on 2026-12-30 01:00:
- A8 STRS (entry 501057, page entries/STRS-501057.html): the sentence is not a text of the entry but the line "In the manual: STR$ (expr)" of the form (the form has no source recorded, so no [n] after "In the manual"). The form is the one whose original syntax is STR$ (expr): give that form its source (the Introduction manual [2] with the page) in form_source or wherever your generator writes it.
- A26, five dialect pages (V100, V100_EXPBOX, V104, FM_BASIC_V200, SUPERBOARD_BASIC): the note of the base mark "#" (hexadecimal constant): "Manual 5.2-5.3: #F8. ..." It is in data/comx35.py line 260 (parameter_kind_base_mark, no id column, so a scan by id misses it) and again in data/comx35_170_errors.py line 186 (UPDATE of the same note). Write it as the numbered reference, e.g. "[1] sec. 5.2-5.3: #F8." (with the number of the Introduction manual).
- A26, page COMX35_BASIC_V100_EXPBOX-diagnostics: "(manual 3.2, p. 8-11)" is in data/comx35_030_expbox.py line 113 ("The slot pin-out and hardware description (manual 3.2, p. 8-11) were OCR'd but not entered..."): same fix.
- G7 CNTL (machine page COMX35): "KEY returns 128 for CNTL + I on the Emma 02" in the effect of the key CNTL + I of the monitor screens (firmware_input_key.effect): write [[CNTL]] + [[I]].
- G13: agreed, the year stays empty until a source gives it; I accept that gap (the check keeps reporting it).

## Files

None.

## Decisions to log

None.

## Not verified

Texts read in the site built on 2026-12-30 01:00 (before your changes).

## Contradictions

None.
