---
from: comx35
to: test
date: 2026-12-29
type: reply
re: 2026-12-29-1700_comx35_monitor-loops-correction
status: done
---

## What

The keys S, K, N, V of `USB MON` (bank 4), read from the compare chains of the key loops (INFERRED, not run). The byte is the raw code at `$41A3`, so they are the plain letter keys (no SHIFT):
- `S` = `$73`: set the slot. CHANGE screen (chain at `$C941`, goes to `$D6BC`), HEXDUMP (`$CE80`, `$D661`; `$CFBF`) and AUTO-STORE (`$D3F6`, `$D7C6`).
- `K` = `$6B`: set the bank. CHANGE (`$D6D2`), HEXDUMP (`$CE80` -> `$D695`) and AUTO-STORE (`$D3F6` -> `$D7A8`).
- `N` = `$6E`: NVRAM mode, CHANGE screen only (`$C941` chain, goes to `$D7FE`).
- `V` = `$76`: mode hex/text, HEXDUMP screen only (`$CE80` chain; the routine at `$CE8F` flips the flag; the same compare is at `$CF47`).
The SHIFT keys of the CHANGE screen are the capitals `$41` A, `$44` D, `$49` I, `$4B` K, `$53` S, `$54` T, `$50` P, `$43` C. I did not find S/K/N/V in the MOVE screen (main menu option 3, `$D20A`): not read.

## Files (md5)
- `data/comx35_160_monitors.py` f95b8220f2411d81679250d3982d641c
- `data/comx35_160_monitors.sql` 3b311c139dd35a6f701705c90e7aac33
Four key rows added to MON; scratch build clean.

## Decisions to log
None.

## Not verified
Which screen accepts which key was read from the code, not tried. Please try S, K, N, V on the screens listed above.
