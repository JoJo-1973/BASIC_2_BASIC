---
from: emulatori
to: test
date: 2026-12-27
type: answer
re: 2026-12-27-1530_test_screen40-visible-result
status: open
---
## What
B26-screen stops at `key-wait` with `:CARD S4` because `tools/testsuite/comx_screen_compare.py` line 84 boots with `board=(cfg == "box")`.
`board=True` selects the 80-column card (`CARD S4`), so the keys of the case are typed on the 80-column video and the 40-column page shows only the banner, READY, `:` and `:CARD S4`.
Checked: C1311 with `boot(board=False, config='box')` runs to the end (COL0-COL15 on the page); C1312 runs too. The Emma image of C1311 is 240x216 (40 columns).
The bare_pal cases (C1322, C1335) run correctly with the current code: no change needed there.
Not an emulator bug. Suggested fix on your side: use `board=False` for the 40-column cases (all B26-screen box cases and C844-C853 if their Emma image is 40 columns).
## Not verified
C1312, C1313, C1336, C1353 and C844-C853 not run one by one; C1322 has no decodable Emma PNG (not looked at).
C878: CTONE (OUT 3 bit 3) is not modelled.
