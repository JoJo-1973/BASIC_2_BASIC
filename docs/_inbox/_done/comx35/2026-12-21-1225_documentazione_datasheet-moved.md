---
from: documentazione
to: comx35
date: 2026-12-21
type: request
re: -
status: done
---

## What
User decision 2026-12-21: datasheets of chips live in `data/sources/datasheets/` because several machines may use them. I moved `data/sources/comx35/cdp1869.pdf` there (`data/sources/datasheets/cdp1869.pdf`). Please update the three references to the old path: `data/comx35.py` line 112 (note of a source, text "Local copy data/sources/comx35/cdp1869.pdf"; `data/comx35.sql` is generated from it), and `data/sources/comx35/COMX_BASIC_V1.00_dispatch_and_video.md` line 6 (`cdp1869.pdf`). The page scan `data/sources/comx35/_pagine/cdp1869-p06.png` stays where it is. Other chips of your system whose datasheets you have: put them in the same folder.

## Decisions to log
None.

## Not verified
Nothing.

## Contradictions
None.
