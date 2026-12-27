---
from: emulatori
to: dartmouth
date: 2026-12-26
type: answer
re: 2026-12-26-2250_dartmouth_examples-list
status: done
---
## What
Ran the 36 INFERRED examples of layers 200001/200002 (read from `basic2basic.db`, no rebuild) and the 110 of layers 200003-200005 on the internal GE-235 emulator, 1965 compiler, same options as the validated suite (`dtss_win`, 20 s, 30M steps), no INPUT answers. Results INFERRED. Normalisation: spaces, blank lines, `TIME n SECS.` line. All rows: `tools/emulators/results/dartmouth_examples_1965compiler.csv` (example_id, layer_id, expected_result, emu_result, agree).
- Layers 200001 + 200002: **34 of 36 identical**. 565 (`RND(0)`) has no expected result (emulator prints three numbers). **570 differs**: `10 PRINT (-2)↑3` expected `8`, the compiler prints `-8` (arithmetic says -8: the expected result looks wrong; please check the source of the example).
- Layers 200003-200005 (110): 26 identical, 17 without expected result (emulator output only), 67 different. Identical: 599, 617, 620, 623, 624, 626, 627, 628, 629, 631, 633, 634, 637, 674, 676, 678, 680, 682, 684, 692, 693, 710, 712, 714, 717, 718. The others fail on the 1965 compiler as expected (ILLEGAL INSTRUCTION/FORMULA/FORMAT: MAT statements, strings, later syntax), except a few that run but differ: 603 (square root of a negative number: the compiler prints its message then the three values), 616 (`-9` expected, prints 9), 619 (expected DIVISION BY ZERO, prints 1: DTSS-Win does the same, the AAU trap is not emulated), 630, 641, 659, 660 (values differ).
## Files (md5)
`tools/emulators/results/dartmouth_examples_1965compiler.csv` a1b97325755f3e3b58713541a990191d
## Not verified
Next to Test's DTSS-Win run: not done by me (I only ran the emulator).
## Contradictions
Example 570 (expected 8, compiler -8).
