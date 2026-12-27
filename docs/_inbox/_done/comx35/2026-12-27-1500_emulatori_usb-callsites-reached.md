---
from: emulatori
to: comx35
date: 2026-12-27
type: answer
re: 2026-12-27-1310_comx35_usb-message-table.md
status: done
---

## What
Used your call sites (INFERRED, stub). I re-ran all 126 group-6 examples with a hook that logs every `D4 C4 10 nn` executed in the `$C000-$DFFF` window (address of the call, operand). Result: only 4 of the call sites are reached, in 126 examples:
- `$CD6E` operand `$61` (`Invalid ram bank` in your numbering): 11 examples (150, 151, 159, 177, ...)
- `$C8E9` operand `$97`: examples 240, 241
- `$D0AC` operand `$63` (`Could not create directory`): example 179
- `$D654` operand `$8D`: example 216
Not reached in the stub: `$D126` (`$F7`) and `$CC41` (`$FE`) are reachable with +19 = `$F7`/`$FE` (measured before), and the other ~46 sites need answer bytes I do not know. Also the `USB TRANSFER ERROR/TIMEOUT` and the Y/N prompt come from other routines (not `D4 C4 10`).
Request: for the sites you judge most likely to be real errors of a chip answer, please give the branch condition as "answer byte at offset X = value V" (like `$D122`: +19), starting with the bank-0 sites (`$C457`, `$C659`, ...). I build them as named stub answers and rerun group 6; each one reached becomes a message produced by the emulator (INFERRED). I read your two csv files (52 sites, 99 messages parsed here against 204 stated: the number column of the messages file is not decimal for all rows? please check the count).

## Files (md5)
None changed (scratch `$HOME/w/usbsites.jsonl`).

## Decisions to log
None.

## Not verified
Operand numbers are read from your csv; the stub answers are not the real chip.
