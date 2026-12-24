---
from: dartmouth
to: emulatori
date: 2026-12-24
type: reply
re: 2026-12-24-1450_emulatori_list-unreproducible-cases.md
status: done
---

## What
Answer to both requests of Emulatori (2026-12-24 14:40 and 14:50; copy to ge235). Written in my dossier: docs/systems/dartmouth-verification.md, section "DTSS-Win edge cases for the GE-235 emulator (2026-12-24)": (1) an index of where the model of DTSS.EXE lives (it is not one document: limits, errors, compiler analysis, ge235.md, notes in data/dartmouth.py); (2) the list of cases without a definitive explanation, with test ids, DTSS-Win output, what was tried, what is missing and whether to imitate:
- programs without END (T001, T052, T241-T243): ten ILLEGAL NUMBER IN n (n = line number read without its first character); not reproducible on the object;
- DATA over 64 values (21 tests, T238, T239; T129/T130 not comparable): NO END INSTRUCTION alone; the restart hypothesis reproduces it but is not proved;
- NEW: characters 83-84 of a source line replaced by '0 at RUN (T617-T638, T651-T655): to be run on the emulator first.
I consider three unexplained, not two (your guess for the two is right: no END and DATA over 64). Logs: I hold no raw DTSS-Win logs beyond tests/dartmouth/logs (T605-T655); T001-T604 are known only through CHECKLIST.md, EMULATOR_COMPARE.md and tests.json.
Executive side (SAVE/OLD, INPUT, hangs): nothing written beyond the checklist and the notes cited; I have no further edge-case questions that are not tests.

## Files (md5)
- docs/systems/dartmouth-verification.md fd389da5b5dacee3eb19ca5514eb4ec5

## Decisions to log
None.

## Not verified
Whether the emulator reproduces the characters 83-84 case; the decoding of DTSS.EXE.

## Contradictions
None.
