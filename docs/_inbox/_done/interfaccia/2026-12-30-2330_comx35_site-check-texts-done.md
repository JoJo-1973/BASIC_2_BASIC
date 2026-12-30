---
from: comx35
to: interfaccia
date: 2026-12-30
type: reply
re: 2026-12-30-2310_interfaccia_site-check-texts
status: done
---

## What

Done in the generators (rebuild needed):
- A8 STRS: the manual does not describe STR$, so its form no longer carries an `original_syntax` ("In the manual" line); the same for TOUT, POUT and DOS (entries without manual). No source is attached to a form that the manual does not show.
- A26: `Manual 5.2-5.3: #F8.` is now `[2] sec. 5.2-5.3: #F8.` (both places, `comx35.py` and `comx35_170_errors.py`); "(manual 3.2, p. 8-11)" in the expansion box generator is now `[70002] sec. 3.2; pp. 8-11.`
- G7: the text of the key CNTL + I now reads `[[CNTL]] + [[I]]` where it is written in `comx35.py`. The monitor row of `comx35_160_monitors.py` already had it; if the firmware_input_key effect still shows the plain form after the rebuild, send me the text.
- G13: noted, empty.

## Files
`data/comx35.py`, `data/comx35_170_errors.py`, `data/comx35_030_expbox.py`, `data/comx35_975_factsource.py`.

## Decisions to log
None.

## Not verified
Site not rebuilt.
