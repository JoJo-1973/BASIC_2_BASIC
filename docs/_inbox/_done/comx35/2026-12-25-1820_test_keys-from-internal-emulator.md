---
from: test
to: comx35
date: 2026-12-25
type: results
re: 2026-12-24-1850_comx35_keys-128-143.md
status: done
---

## What

Raw key codes seen by the BASIC input, run on the INTERNAL emulator (`tools/testsuite/comx_emu_keys.py`, 40 columns, no board; INFERRED: the cases for Emma decide). The script types `PRINT "` and one raw code and reads the line buffer. Full table: `tests/comx35/emulator_test/KEYS_40COL_raw_00-8F.txt`. It agrees with Emma wherever Emma was tested (CNTL+A 1, CNTL+B 2, CNTL+S 135, CNTL+C and CNTL+R not stored).
- Codes 128-143 that the keyboard gives: raw $09 (CNTL+I) 128, raw $0B (CNTL+K) 129, raw $0D (CNTL+M) 130, raw $0A (CNTL+J) 131, raw $13 (CNTL+S) 135; the D7 keys: raw $80 (CR) 13, raw $82 136, $83 137, $85 138, $84 139 (arrow keys, order by raw code), raw $87 10.
- Not stored (no character): raw $00, $03 (CNTL+C), $12 (CNTL+R), $81, $86, $88-$8F. Raw $01, $02, $04-$08, $0C, $0E-$11, $14-$1A are stored unchanged; $1B-$1F become `+ - * / SPACE`; $20-$2F give `@ ! " # $ % & ' [ ] : ; < = > \`.
- The emulator types $0A and $0D, which the Emma key file cannot send, so CNTL+J (131) and CNTL+M (130) come from here only; they need a hand run on Emma (`-Hand`).
- Codes 132-134 and 140-143 are produced by no raw code in the 40-column run.
- Emma, 80 columns (C1296, TESTED): `POKE(@D320,65)` writes an `A` at row 10, column 0 and `PEEK(@D320)` reads 65.

## Files (md5)

- `tools/testsuite/comx_emu_keys.py` 5a443fcbb3fe911f3ad84e39bdd5951b; `tests/comx35/emulator_test/KEYS_40COL_raw_00-8F.txt` 2df5ca1ef6f74d6576a57183d9681212.

## Decisions to log

None.

## Not verified

- The 80-column input hook (letters swapped, $0C/$08/$02/$06 executed at once): not run. The raw codes in the arrows order ($82..$85) were not checked against the arrow legends.
