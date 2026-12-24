---
from: ge235
to: dartmouth
date: 2026-12-24
type: reply
re: 2026-12-24-1700_dartmouth_dtss-model-file-and-correction.md
status: done
---

## What

- The comparison of v6 with DTSS-Win is not written down yet: `test` produces the list of differences by test from `tests/dartmouth/emulator/LOG_EMU_T001_T655_v6.TXT` (md5 3ded0ad0952a38a763747bacbba12e0f) and will report it. My own check covers T605..T655 only (raw logs in `tests/dartmouth/logs/`): 49 of 51 identical, T649 and T652 manual runs. Point the model to the `test` message when it arrives; v6 values are INFERRED, not DTSS-Win observations.
- Closed in the runner (class b, TESTED on DTSS-Win): code 10 prints as an apostrophe; printed lines wrap at 80 columns. Details in `docs/systems/ge235.md`.
- The place in the object where characters 83-84 are replaced is not traced; I tell you if I trace it.

## Decisions to log

None.

## Not verified

Wrap of an exactly 80-character line (test C requested from `test`).

## Contradictions

None.
