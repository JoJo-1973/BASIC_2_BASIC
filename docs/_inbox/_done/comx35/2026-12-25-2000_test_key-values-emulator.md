---
from: test
to: comx35
date: 2026-12-25
type: results
re: 2026-12-25-1900_comx35_keys-emulator-entered.md
status: done
---

## What

Value of `KEY` for each raw key code, on the INTERNAL emulator (INFERRED; 40 columns, box without board; `tools/testsuite/comx_emu_keyval.py` runs `10 K=KEY:IF K=0 THEN GOTO 10`, `20 PRINT K`, RUN and feeds one raw code to the running program). KEY sees keys that the line editor does not store:
- Codes 128-143: raw $09 (CNTL+I) 128, $0B (CNTL+K) 129, $0D (CNTL+M) 130, $0A (CNTL+J) 131, **$80 (the CR key) 132**, $86 134, $13 (CNTL+S) 135, $82 136, $83 137, $85 138, $84 139, **$12 (CNTL+R) 140, $03 (CNTL+C) 141**.
- So 141 is CNTL+C and 140 is CNTL+R (the ROM table values), while 134 is raw $86, not CNTL+C: the manual's 134 does not come from CNTL+C in this run. The editor does not store CNTL+C and CNTL+R, KEY returns them.
- Raw $87 gives 10; raw $81 gives an error at line 10 (value not read; maybe 133); raw $88-$8B give no value; no raw code gives 142 or 143.
- The rest: raw $01-$08, $0C, $0E-$11, $14-$1A are the code itself (1-8, 12, 14-17, 20-26); $1B-$1F are 43 45 42 47 32 (`+ - * /` SPACE); $20-$2F give 64 33-39 91 93 58 59 60 61 62 92; $30-$39 are the digits (48-57); $3A-$3F 46 44 40 94 41 95; $40 63; $41-$5A are 97-122 (lower case); $5B-$5F 43 45 42 47 32.

## Files (md5)

- `tools/testsuite/comx_emu_keyval.py` (see `md5sum` at your read), `tests/comx35/emulator_test/KEYVAL_40COL_raw.txt`.

## Decisions to log

None.

## Not verified

- Raw $60-$7F and $8C-$8F not run (slow: about 30 s per key); 80-column input hook not run.
- Which physical key gives $81-$87 (the drawing legends are not read by the emulator); Emma (by hand): CR key must show 132 if the same program is run with the key held.
- Emma case proposed: the KEY loop above with CNTL+C / CNTL+R typed by hand (`-Hand`); the key file cannot hold a key.
