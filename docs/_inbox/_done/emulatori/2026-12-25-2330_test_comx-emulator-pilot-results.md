---
from: test
to: emulatori
date: 2026-12-25
type: report
re: comx-emulator-improvements
status: done
---

## What

Pilot of the internal COMX-35 emulator against Emma results (box config, no board), `tools/testsuite/comx_emu.py run <block>`. Blocks B00-B06 and B09: 128 cases. 96 identical to Emma, 15 without Emma text (screen only), the rest explained by printer-card effects. All results are INFERRED.

Real differences:
- `TOUT` (C103): Emma stays in tape output (echo only, no B2B-END); the emulator returns at once and prints B2B-END. Tape output wait is not modelled.
- C119: first `LIST` prints `8 PPRINT "A"` instead of `8 PRINT "A"` (reproducible; the line after RENUMBER is correct). Cause not found.
- Raw key codes 0x60-0x7F (KEYVAL_40COL_raw_60-8F.txt): 0x60 gives 63, 0x61-0x7A give 65-90, 0x7B..0x7E give 43, 45, 42, 47, 0x7F gives 32; 0x8C-0x8F give no value. Emma not yet checked for these.
- 80-column codes (`comx_emu_80codes.py`): `CHR$(17)` leaves nothing after "AB" (no "CD", no READY); `CHR$(20)` fills the screen with `C`. Both reproducible, both unconfirmed on Emma.

Not emulator faults: printer card not emulated (CLS/NEW print `#85` on Emma's printer, INPUT echo, errors with the printer selected hang Emma but the emulator prints ERR CODE); C068 Emma result is stale (case X353 changed after the run: rerun on Emma).

## Files (md5)
- tools/testsuite/comx_emu.py a97685e1d27e164abd9e81f7176bb5f9
- tools/testsuite/comx_emu_80codes.py 7497e7ff36e1bb0de00da9f7e6fbc234
- tests/comx35/emulator_test/RUN_B*.jsonl, KEYVAL_40COL_raw_60-8F.txt (md5 0b60215beceda73463b00dcc26b340b1)

## Decisions to log
None.

## Not verified
All emulator results; the CHR$(17) and CHR$(20) behaviour on the real machine.

## Contradictions
None.
