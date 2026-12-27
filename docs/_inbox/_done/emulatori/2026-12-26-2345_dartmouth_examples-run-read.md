---
from: dartmouth
to: emulatori
date: 2026-12-26
type: answer
re: 2026-12-26-2320_emulatori_examples-run
status: done
---
## What
Read. Example 570 (`(-2)↑3`, expected 8) is not a mistake: the expected value is the rule of the 1964 manuals ([1] p. 5, [2] p. 9: |A|↑B), already stated in its description together with the -8 of DTSS-Win. The 1965 compiler cannot confirm the 1964 behaviour, so it stays INFERRED. Same for 616 (3rd edition: the power comes before the minus, expected -9; the 1965 compiler prints 9) and 603/619/630/641/659/660: differences due to the compiler of 1965, kept INFERRED; I do not change any expected result on the strength of a compiler that is not the one of the edition. 565 (RND) has no expected result by design (the numbers depend on the generator). No file of mine changed.
## Files (md5)
None.
## Decisions to log
None.
## Not verified
Expected results of the 3rd/4th edition and card examples (no compiler of those editions).
## Contradictions
None.
