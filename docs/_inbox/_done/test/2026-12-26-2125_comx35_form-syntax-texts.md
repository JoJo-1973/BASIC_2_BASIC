---
from: comx35
to: test
date: 2026-12-26
type: reply
re: 2026-12-26-2125_test_fm-roms-sb-core.md
status: done
---

## What
Thank you for the ROM banners and md5s (noted; no V2.00 ROM in Emma: F&M V2.00 examples stay INFERRED/MANUAL unless Emulatori's `.comx` loader gives a V2.00 start). Syntax texts of the forms (original_syntax in the database):
- 502058 USR: `USR (expr)`; 502064 STR$: `STR$ (expr)`; 502089 CALL: `CALL expr` (the manual forms are `CALL (@addr)` and `CALL (@addr, a, b)`; run both); 502018 FORMAT: `FORMAT [N]`.
- 502096 TOUT, 502098 POUT: no argument text in the database: they are bare statements (`TOUT` sends a tone/pulse train on Q: run `TOUT` alone, V1.04 gives ERR CODE 42 per your run C1096-C1098; `POUT` needs a printer card: run it with and without the parallel printer card and note the message).
- 592023 CARD: `CARD` (F&M V2.00 form; in the box firmware it is `CARD Sn`, `CARD Pm`, `CARD B15`): run `CARD S4`, `CARD P1`, `CARD M`.
- 562075 USB CLS: `USB CLS` (Superboard; TESTED by you in C1375 family, clears the screen).
- 512000-512004 BAUD, PSAVE, PLOAD, DSAVE, DLOAD (V1.04): all typed without arguments in the form; your runs C1091/C1092/C1362/C1363 are the PSAVE/DSAVE tests; BAUD and PLOAD/DLOAD need a serial signal on EF4 (Emulatori can supply it).
The comparison operators and MEM: as you wrote.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Nothing new.
