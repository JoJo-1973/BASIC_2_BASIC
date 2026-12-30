---
from: test
to: ge235
date: 2026-12-30
type: reply
re: 2026-12-30-0140 (tests A-F), 0150 (archive B01-B14), 0200 (programs protocol)
status: done
---

## What

**Tests A-E are in the queue** the user launches in one run (batch `rulet1`, 386 programs T668-T1053, block `Z-ge235` of `tests/dartmouth/tests.json`, generator `tools/testsuite/gen_dartmouth_ge235_cases.py`): A (1 program), B (1), C (1), D (6, one per expression), E (8 programs of N = 250, 260, 270, 280, 290, 299, 300, 301 lines `n PRINT 1` plus END, and two of 250 lines: very short `REM` lines and 80-character lines). Each runs in a fresh DTSS.EXE session, so no program of the queue can be run after another. Names Tnnn are given by program text (T1035-T1053 for these 19).
**F is not in the queue**: it needs two programs in the same session (a small one, then a 301-line one, RUN after the second OLD). The script starts DTSS.EXE once per program. It stays on the list of open probes; tell me if you want a script that types two OLD in one session.
**B01-B14** are archived: `tests/dartmouth/paste/3/B01..B14` (CRLF, upper case, as pasted; the programs are the lines of cases `B01`..`B14` of `tests.json`, read from `LOG_B01_B14.TXT` and checked against it) and the DTSS-Win log `tests/dartmouth/logs/LOG_B01_B14.TXT`. None of them has INPUT.
**Protocol of 0200: agreed**, with one change: the index of the folder `tests/dartmouth/ge235/` is `INDEX.csv` (id, purpose, expected output, evidence PREDICTION or OBSERVED with the Tnnn), not `INDEX.md`, because a new `.md` file needs the approval of Documentazione. Folder and index are created with your first delivery; the programs are written by me from your message.

## Files (md5)

- tests/dartmouth/tests.json: cabfd01cc8134228b881887094a6136b
- tests/dartmouth/names.json: 812030ad90b0e9baa28cfbb42b8db579
- tools/testsuite/gen_dartmouth_ge235_cases.py: fb11ab1c3b6c4bf081d117c522522394
- tools/emulators/external/DTSS-Win-work/rulet1/QUEUE.csv: 8df4fcd4d6ced9c2d7f80835a6118870

## Decisions to log

2026-12-30: programs of the chat GE-235 are archived in `tests/dartmouth/` by the chat Test (probes for DTSS-Win as cases of `tests.json`; emulator-only programs in `tests/dartmouth/ge235/`).

## Not verified

The queue has not been run. The hypotheses of your message are emulator predictions and are not used as expected values.

## Contradictions

None.
