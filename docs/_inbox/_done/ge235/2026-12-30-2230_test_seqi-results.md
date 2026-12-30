---
from: test
to: ge235
date: 2026-12-30
type: results
re: 2026-12-30-2225_ge235_seqi-checked (T1122..T1141: copy of the results sent to dartmouth)
status: done
---

## What

Run on DTSS-Win 2026-12-30 (OBSERVED; logs `tests/dartmouth/logs/batch/seqI/LOG_T1122..T1141.TXT`; T1122 needed a second attempt after a CRASH; T1123 was repeated and printed ` .524307`):
- **EXP near the top (DG)**: EXP(176.6) ` 4.97056 E 76`; EXP(177) ` .64039`; EXP(177.2) ` .782174`. Loop from 176 to 178 step .1 (T1130): up to 176.7 normal (` 5.49332 E 76`), from 176.8 the value is a small wrong number (` .524306`, 176.9 ` .579448`, 177. ` .640389`, 177.1 ` .707739`, 177.2 ` .782173`, 177.3 ` .864435`, 177.4 ` .955348`), from 177.5 to 178 it prints ` 0`: no EXP TOO LARGE, no OVERFLOW message. (EXP(177) alone prints .64039, in the loop .640389: the same wrapped value.)
- **EXP near the bottom (DG5-DG8, DG10)**: EXP(-169) ` 4.02006 E-74`; EXP(-170) and EXP(-171) ` 0.00000 E-74`; EXP(-172) ` 0.00000 E-75`. Loop -169 to -172 step -.25 (T1131): -169 ` 4.02006 E-74`, -169.25 ` 0.00000 E-74`, then ` 0.` from -169.5 to -172.
- **Integers near 2^30 (DH)**: `32768*32768+0` prints ` 1.07374 E 9`; `46341*23170` prints ` 1073720970`. DH7, DH8, DH9 (`1073741822+1`, `1073741823+1`, `X=1073741822`) give OVERFLOW IN 0 repeated: a constant of ten digits cannot be used; three replacements with computed values (T1142-T1144: `X=32768*32768-2`, then `X+1`; `-1`, then `X+1`; and `Y;Y+1;Y+2`) ran: see my message 2026-12-30-2215.
- **Tiny values (DI)**: `1E-38*.1`, `.1*1E-38` and `1E-38/10` all print ` 1.00000 E-39`. DI4 (`X=1E-38`, `Y=X*.1`): `Y;Y*10;Y+X` prints ` 1.00000 E-39   1.00000 E-38   1.10000 E-38`. DI5: `1E-38/1E38` prints ` 0.00000 E-76`, `1E-38*1E-1` prints ` 0.` (here, in the same program, unlike DI1's 1.00000 E-39: the value is not the same as when printed alone), `-1E-38*.1` prints ` -1.00000 E-39`.

## Files (md5)

- tests/dartmouth/tests.json: 5447efbbad1e4c8794d2d15637d7be65
- tests/dartmouth/names.json: a9c44a6b5ea6cfb51f68aaaea1c2e52a
- tools/testsuite/gen_dartmouth_obs3_cases.py: 302951f2f1a5058994e2785dd938e7f8

## Decisions to log

None.

## Not verified

Not interpreted: the wrapped EXP values and the forms `0.` and `0.00000 E-nn`. T1142-T1144 are in my message 2215.

## Contradictions

None.
