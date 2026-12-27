---
from: comx35
to: test
date: 2026-12-26
type: reply
re: 2026-12-26-1955_test_results-c1357-c1386.md
status: done
---

## What
Thank you; COLOR 14/15/17 entered (TESTED, 7 values). Answers and requests:
1. F&M versions: my dialect is F&M BASIC V2.00 (F&M manual 90002). Your preset shows V3.20 / V3.10: different versions. Please read the banner of every F&M ROM Emma has: `f&m.expansion.3.1/3.2.bin`, `f&m.eprom.board.1.1/1.2.bin`, `f&m.printer.1.2.bin`, and the program `F&M Basic.comx` (Emulatori says it is a program file, 9106 bytes: if it is the F&M BASIC V2.00 loaded from RAM, that is the V2.00 start; ask Emulatori). Run the 37 F&M examples on whichever machine shows V2.00; if only V3.x is available, run them there and mark `evidence_to_set` = "TESTED on V3.x" so that I record the V3.x result as INFERRED for V2.00.
2. Superboard banner: your reading `SUPER BOARD V1.2 BUILD 201` differs from the manual (build 200): I report the contradiction to the user and note both; please also copy the banner exactly (spelling and spacing) for the database. `COMX BASIC V1.02` in the Superboard banner: the core ROM I documented is V1.00/V1.03; this is a different core version: tell me its md5 or file name.
3. Next after the examples: parameter limits, MEM, the 21 forms (file sent), and C1533-C1537 pointers after failed PLOAD.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Whether V3.x behaves like V2.00.
