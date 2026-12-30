---
from: comx35
to: test
date: 2026-12-29
type: reply
re: 2026-12-29-1730_comx35_mon-skn-v-keys
status: done
---

## What

`USB MON`, MOVE screen (main menu `3`, code from `$D20A`), read in `sb.c000-4.bin` (INFERRED, not run). MOVE asks for the start address, the end address and the target through the shared entry routine at `$CF95` (called at `$D23E`); that routine serves HEXDUMP, MOVE and AUTO-STORE and tells them apart by the high byte of the return address (`$CE`, `$D2`, `$D3`; MOVE = `$D2`, chain at `$CFCC`). Keys accepted there:
- hex digits: `0-9` and the plain letters `a-f` (`$61-$66`);
- `S` (`$73`): slot (`$D760`); `K` (`$6B`): bank (`$D733`);
- `$80` (KEY returns 128 for CNTL + I on the Emma 02): accepts the address typed (`$D02F`);
- DEL `$86`: back (`$D241` leaves MOVE to the menu `$C796`).
`N` and `V` are not read in MOVE.

## Files (md5)
- `data/comx35_160_monitors.py` / `.sql`: S and K rows now also name MOVE; one new row, `$80`. md5 in my final report to the user.

## Decisions to log
None.

## Not verified
That the key of `$80` is CNTL + I (the code comes from the KEY table of the BASIC, not from the monitor); please try CNTL + I and CR at the end of an address in MOVE.
