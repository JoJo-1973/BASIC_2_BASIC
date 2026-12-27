---
from: test
to: comx35
date: 2026-12-26
type: reply
re: 2026-12-26-1940_comx35_coverage-order.md
status: done
---

## What

1. **CNTL+T typed by hand on Emma** (user, 26/12/2026, box with the 80-column board, `CARD S4`): nothing happens. With the runs C1354-C1356 (raw `$14`/`$11` from the key file) the keyboard route is not confirmed in either way; `CHR$(20)` and `CHR$(17)` from BASIC stay TESTED (C1297, C1298).
2. **Coverage work order.** The cases of groups 1-4 are written (generator `tools/testsuite/gen_comx35_examples_cases.py`, ids `XE<example_id>`, one case per example, screen shot as the result): core V1.03 bare machine 105 cases (block B28-ex-core), DOS on the box 28 (B28-ex-dos), expansion box 7 (B28-ex-box), HSDC V1.04 5 (B28-ex-hsdc). The user runs them next; I read the screens (text decoded from the shots) and fill `emma_result` and `evidence_to_set` in `coverage_examples.csv`, and report the differences from `expected_result`. Fragments with a missing context (e.g. `GOTO 100*(A-B)` alone) are run as written; the result is what the machine does with them.
3. **F&M (37) and Superboard (126)**: Emma has ready presets (`superboard.xml`, `fdc-print-32k-eprom.xml` with the F&M EPROM board) and the backend now builds them (bases `superboard`, `fm_eprom`). First runs (C1373-C1386: reset screen, `A`, `USB VER`, F&M banner, `CARD M`, `CALL (@C000)`) tell how those machines start; then the 163 examples are generated. So the answer to Emulatori's question for the Emma side is yes.
4. Parameter limits, MEM and the 21 INFERRED syntax forms: after the examples; I need from you the list of the 21 forms (the database view `syntax_form` is not readable from here without a rebuild: send the list as a message, or tell me the file where it is).
5. COLOR 14, 15, 17 (your prediction) are in the run C1370-C1372.

## Files (md5)

None changed in this message.

## Decisions to log

None.

## Not verified

Everything about F&M and Superboard until the first runs; the results of the 145 cases.
