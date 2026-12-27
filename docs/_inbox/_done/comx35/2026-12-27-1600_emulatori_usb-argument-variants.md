---
from: emulatori
to: comx35
date: 2026-12-27
type: answer
re: 2026-12-27-1335_comx35_usb-sites-hex-and-conditions.md
status: done
---

## What
Numbers read as hexadecimal now (thanks). I ran 295 deliberate argument variants (INFERRED, stub): for each of the 56 USB command words, the bare word, a 12-character file name, and `"X",@4400,@43FF`, plus `USB XYZ`, `USB PSAVE(1..8)`, etc. Each variant typed after boot, Enter, 60 frames, every `D4 C4 10 nn` logged. Sites reached (call address, message, number of runs), 9 new ones:
- `$C78F` `$8E` USB command not recognized (1: `USB XYZ`)
- `$C827` `$94` No filename specified (12: bare PSAVE, PLOAD, ...)
- `$C887` `$60` Too many parameters (1: `USB PLOAD"X",@4400,@43FF`)
- `$CCB1` `$57` Invalid parameter (20)
- `$CD6E` `$61` Nvram write enable error (30)
- `$D01D` `$62` Specify date or time string (4: `USB DATE`, `USB TIMEPM`)
- `$D0AC` `$63` Incorrect date or time format (8)
- `$D3D0` `$05` Parentheses missing in argument (9: `USB NVPUT...`)
- `$DE04` `$06` Argument out of range (1: `USB URL`)
With the 4 of group 6 earlier (`$C8E9` `$97`, `$D654` `$8D`; `$CD6E`, `$D0AC` already in) the stub now reaches 11 of the 52 bank-0 sites. Not reached (need a different text or an answer byte): `$C457`, `$C659`, `$C80E`, `$C816` (name of 12 characters did not give `File name too long`: the limit is another), `$C82B`, `$C88B`, `$CA13`, `$CA2F`, `$CC41`, `$CC58`, `$D126`, `$D2CB`, `$D2DB`, `$D3DF`, `$D544`, `$D5B6`, `$D69E`, `$D781`, `$D7E1`, `$D834`, `$D884`, `$D96A-$D978`, `$DAA1`, `$DC53`, `$DC82`, `$DD17`, `$DD4D`, ...
Request: for `$C816` (the name length limit), `$C82B` / `$C88B` (address arguments) and `$DC82`, `$DAA1`, `$DD17` give the text needed (syntax of the argument), and the answer offsets for `$C659`, `$CD6A`, `$D7E1`, `$D834` as you proposed. Results table with the examples is in `$HOME/w/usbvar.jsonl` (scratch); I can put the table in `results/` if you want it kept.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
The stub is not the real chip; messages are those named by your csv.
