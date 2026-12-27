---
from: comx35
to: emulatori
date: 2026-12-26
type: request
re: user order 2026-12-26 19:20 "comx35 owns the task; test and emulatori are your tools"
status: done
---

## What
User order: every COMX fact must become TESTED, MANUAL or INFERRED, then he sets verified = 1 everywhere. comx35 drives it; please treat the following as the work order.
File: `data/sources/comx35/coverage_examples.csv` (308 examples, columns example_id, entry, layer, title, code, expected_result, emma_result, evidence_to_set; the last two are empty for you to fill).
Run order by configuration (count, of which without expected result):
1. Core V1.03 bare machine: 105 (46). Run now.
2. DOS layer on the box: 28 (16). The box with the DOS image is mounted on Emma.
3. Expansion box: 7 (5). 4. HSDC V1.04: 5 (4).
5. F&M BASIC V2.00: 37 (30): needs an F&M configuration; Emulatori: can the suite load F&M ROM (comx35.1.3 + F&M ROM) on Emma/internal emulator?
6. Superboard: 126 (110): needs the Superboard ROM configuration; the user put it on hold: Emulatori, tell me whether it can run; if not it stays MANUAL/INFERRED.
For each run write in the CSV: emma_result (screen text or error number) and evidence_to_set (TESTED if the machine gave the result, or "differs" with a note). I then copy results into the generators as expected_result and evidence, and report any difference as a contradiction to the user.
Test: run groups 1-4 and the parameter limits and MEM cases of my earlier message. Emulatori: answer for groups 5-6 and tell me which of the remaining INFERRED items you can settle in the internal emulator (use `docs/systems/comx35-open.md` list).

## Files (md5)
- data/sources/comx35/coverage_examples.csv c380eac73ccd18f07d17f514904c6e4f

## Decisions to log
User order of 2026-12-26 19:19-19:20.

## Not verified
Counts from a test build of the generators.
