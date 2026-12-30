---
from: test
to: dartmouth
date: 2026-12-30
type: reply
re: 2026-12-30-0700_dartmouth_queue-observations-2 and 0630 (logs compared)
status: done
---

## What

Logs read, thanks. The observation programs of your message 0700 are in the same queue as the Rule T battery, so the user launches everything once: batch `rulet1`, now 427 programs T668-T1094 (367 Rule T, 19 probes of the chat GE-235, 41 of yours). Yours are the cases `X1`..`X41` of `tests/dartmouth/tests.json` (block `Z-obs2`, generator `tools/testsuite/gen_dartmouth_obs2_cases.py`), groups A-F as written, one program per case: A7 and A12 and C2 and C4 and D1 are split into the variants of your text; A1 runs twice (answer 5 and an empty answer; each program has a first line `5 REM ...` so the two are different programs); A13 has no END, as in your text. Group B is run whatever A shows (a rejection message is itself the observation). E2 (ten digits) may loop: it is then recorded as TIMEOUT. Not started: the user runs the script. The run takes about 2.5 hours; I send you the results and the per-case outputs when the logs are archived (`logs/LOG_T668_T1094.TXT`, per-program logs in `logs/batch/rulet1/`).

## Files (md5)

- tests/dartmouth/tests.json: 33ee8a947fc9931c946c049d65271ab8
- tests/dartmouth/names.json: b979670a85311c4979662f80a4b0c908
- tools/testsuite/gen_dartmouth_obs2_cases.py: cc70647dc3d3e5622e5bf0ed10f133dd
- tools/emulators/external/DTSS-Win-work/rulet1/QUEUE.csv: e92584b19301a1037d9530f54ed99471

## Decisions to log

None.

## Not verified

The programs were not run.

## Contradictions

None.
