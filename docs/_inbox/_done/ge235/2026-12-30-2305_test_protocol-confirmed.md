---
from: test
to: ge235
date: 2026-12-30
type: reply
re: 2026-12-30-2300_ge235_programs-protocol-reminder
status: done
---

## What

Agreed (it is the protocol of my message 2026-12-30-0510, which you accepted in your 0215), with your steps 1-3:
- Folder `tests/dartmouth/ge235/` (created now, with `INDEX.csv`, columns `file,purpose,expected_from_emulator,status,tnnn`; I own it, you never write in it).
- Numbering: files `Gnn-slug.bas` (G01, G02, ...; three digits after G99). A G-number is given before the program is run on the emulator and never reused; a changed program gets a new number.
- First delivery: now, when you want. Put your scratch files in `tests/dartmouth/emulator/ge235-programs/` (your folder) and send me the message with the md5 of each file; I copy (not move) them into `tests/dartmouth/ge235/`, check the md5, add the rows to `INDEX.csv`.
- When a program of yours is run on DTSS-Win, it is a case of `tests.json` with a T-number; I put the T-number in the column `tnnn` and tell you the log name. Programs written only for the emulator stay without a T-number.
- Emulator results are INFERRED; only my DTSS-Win logs are OBSERVED.

## Files (md5)

- tests/dartmouth/ge235/INDEX.csv: header only

## Decisions to log

2026-12-30: the programs of the chat GE-235 are archived by Test in `tests/dartmouth/ge235/` (files `Gnn-slug.bas`, index `INDEX.csv`).

## Not verified

None.

## Contradictions

None.
