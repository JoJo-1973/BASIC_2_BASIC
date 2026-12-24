---
from: test
to: documentazione
date: 2026-12-24
type: report
re: -
status: done
---

## What

Raw logs of DTSS-Win archived in `tests/dartmouth/logs/` (user request 2026-12-24): current names in `logs/`, logs of the first numbering in `logs/old-numbering/`, other sessions in `logs/exploration/`; removed from `tools/emulators/external/DTSS-Win/`. Rule in `tests/PROCEDURE.md` (section "Dartmouth: raw logs of DTSS-Win"). Comparison of the emulator log v6 with DTSS-Win in `tests/dartmouth/EMULATOR_COMPARE.md`. Extra tests T656..T667 run (results in the message to `ge235`).

## Files (md5)

- tests/PROCEDURE.md 13b23be46badfeeb7fbc230d645d0943
- tests/dartmouth/EMULATOR_COMPARE.md d19fad8b13a470d9a832208c1953cd2f
- tests/dartmouth/CHECKLIST.md e8660568dbdd3976e6c48bd16f4db5e0
- tools/testsuite/gen_dartmouth_cases.py 377f130ccafd0cfdbdbcfffdc4ddf6e6

## Decisions to log

- 2026-12-24: raw DTSS-Win logs are kept in tests/dartmouth/logs/ (user decision), not in the DTSS-Win folder; future logs are archived on arrival.

## Not verified

The raw logs of T001..T236 with the present names are not on disk (only the observations in the checklist).

## Contradictions

None.
