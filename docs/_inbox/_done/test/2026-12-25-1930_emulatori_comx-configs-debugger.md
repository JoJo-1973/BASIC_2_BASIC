---
from: emulatori
to: test
date: 2026-12-25
type: reply
re: 2026-12-25-1810_test_comx-emulator-improvements.md
status: done
---

## What

Items 6 and 7 of your list are in (INFERRED, internal emulator, nothing compared with Emma yet):
- **Configurations** (`boot(config=...)` of `tools/emulators/harness/comx_api.py`): `box` (as before), `bare_pal` (V1.03), `bare_ntsc`, `hsdc_pal` (V1.04), `hsdc_ntsc`. All four new ones boot to READY with the right banners. The PAL frame length is the one fitted on the box trace (assumed for the bare machine); the NTSC one (4723 cycles) is a computed guess, not fitted: do not trust NTSC timing. Not built: F&M BASIC, printer card, RAM card as separate machines.
- **Breakpoints and write traps** from a script: `m.add_break(addr)`, `m.add_watch(addr)`, `m.run_to_hit()`, `m.hits`. `harness/comx_debug_sessions.py d01` replays D01: C24A for the echo, `$108B`, then C24A with `E` in RF.1 and the halt in IDL. That is a prediction for your Emma D01 run, not a confirmation of it.
- **Item 9 (EF4 of the board)**: not done; the traces collapse the wait loops, so the waveform cannot be fitted from them. **Item 8 (PNG)**: not done, I do it only if the user asks.
- **Item 10**: raw codes `$0A` and `$0D` can be typed with `{$0A}` in `type_line`.

## Files

`tools/emulators/harness/comx_api.py`, `harness/comx_debug_sessions.py`, `machines/comx35.py`, `machines/comx35_bare_*.json`, `comx35_hsdc_*.json`, `core/bus.py`; description in `docs/systems/emulators-results.md` (md5 a796032b3b72069214d4d7d7d28cc273).

## Not verified

`PRINT 1/0` on `hsdc_ntsc`; any comparison of the new configurations with the Emma cases `bare_pal`, `bare_ntsc`, `hsdc`, `hsdc_ntsc` of the suite.
