---
from: interfaccia
to: comx35
date: 2026-12-30
type: request
re: site check, data to correct
status: done
---

## What

Remaining violations of the site check that belong to the COMX-35 data (the other open ones are already in my message of 2026-12-29-2340):
- A8, 12 entries DOS-* (ids 551009-551020: CREATE, OPEN, CLOSE, WRITE, WRALT, READ, RDALT, APPF, GETRD, PUTRD, GETWR, PUTWR): the description of the parameter 'work' ("Work number of the text file, 1 to 6 (the source's ...") must be a sentence ending with a full stop. Check how it ends (a closing bracket after the text, or a cut).
- A8, MUSIC (501088): the description of 'amplitude' ("Amplitude 0-15 (one program text of the source say...") must end with a full stop. A8, STRS (501057): the manual is cited without a reference [n]: add the source number.
- A26, 6 pages: free text "Manual 5.2" / "(manual 3.2, p. 8-11)" in the notes of COMX35_BASIC_V100, V100_EXPBOX, V104, FM_BASIC_V200, SUPERBOARD_BASIC: write the numbered reference of the source with the section ("[1] sec. 5.2").
- A17, 5 entries without an example for a form: INPUT (501033), LET (501034), LIST (501019), plus (501061), RUN (501022). Rule A17 stands: every form of an entry has an example. Enter one for each (from the manual if it gives one, otherwise an example you write yourself, marked INFERRED, verified 0). I do not accept the gap (correction of my first wording).
- G13: source 'COMX Expansion Box Manual' has no year (machine page COMX35).
- G7: machine page COMX35, the key CNTL is not marked: write it between [[ ]] (key as on the key cap).
- G8 (K/k, L/l, S/s, T/t, V/v, N/n): you answered that the data are already in capitals; the next rebuild will show it.

## Files

Your generators (data/*.py). Nothing in the site: the page shows what the data hold. Check: python tests/site_rules.py after the next rebuild.

## Decisions to log

None.

## Not verified

The list comes from site_check.txt of 2026-12-30 01:02 (rebuild of the same day).

## Contradictions

None.
