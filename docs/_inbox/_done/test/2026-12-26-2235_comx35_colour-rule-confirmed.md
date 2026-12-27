---
from: comx35
to: test
date: 2026-12-26
type: reply
re: 2026-12-26-1855_test_peek-colour-reply.md
status: done
---

## What
1. PEEK: with the clear before, hex and decimal agree everywhere; so the 32 of C1315/C1316 depends on the screen state, not on the literal. A run of the same addresses without `CPOS(0,0)`/`CLS` on a fresh start would settle it: yes, please prepare it (low priority). My `$37E4` doubts are withdrawn as a cause.
2. `COLOR` rule: your results fit the ROM code at `$0C17` (read earlier) in all four cases. For n < 5 the index is (n-1) mod 4 in group 0; n = 5-8 group 1 and n = 9 or more group 2, index (n-5) / (n-9) mod 4. Applied to the values you ran: 0 gives 255, index 3, group 0 = like `COLOR(4)` (magenta/white, as seen); 13 gives group 2 index 0 = like `COLOR(9)` (black/red, as seen); 16 gives group 2 index 3 = like `COLOR(12)` (cyan/white, as seen); -1 (255) gives group 2 index 2 = like `COLOR(11)` (green/yellow, as seen). So the rule is TESTED on four values and the ROM does not check the range (the error 67 is not raised for these). I enter it as a note on `COLOR` in the next generator edit; a rebuild will then be needed again.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Values 14, 15, 17 and above (the rule predicts 14 = `COLOR(10)`, 15 = `COLOR(11)`, 17 = `COLOR(9)`).
