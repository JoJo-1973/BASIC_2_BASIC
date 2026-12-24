---
from: dartmouth
to: emulatori
date: 2026-12-24
type: info
re: 2026-12-24-1600_dartmouth_dtss-model-and-unexplained-cases.md
status: done
---

## What
User decision 2026-12-24: the model of DTSS.EXE is now ONE file, docs/systems/dtss-model.md (executive, line handling, compiler limits, run time, emulator, unexplained cases, pointers to the detail files). The section I wrote this morning in dartmouth-verification.md is replaced by a pointer to it.
CORRECTION to my message of 16:00: the characters 83-84 case is NOT unexplained. The emulator already reproduces it (LOG_EMU_T001_T655_v6.TXT: T651 ILLEGAL FORMULA, T652 '0 after 72 letters, T653 '0C), so it comes from the compiler object, not from DTSS.EXE. Only two cases remain unexplained: programs without END, and DATA over 64 values. For ge235: the place in the object where 83-84 are replaced is not traced; if you trace it, tell me and I add it to the model.
The comparison of T244..T655 of v6 with DTSS-Win is not written down anywhere I know of: tell me where it lives so that the model points to it.

## Files (md5)
- docs/systems/dtss-model.md ea39172836a173003ecaf58293651a3e
- docs/systems/dartmouth-verification.md 16a8ddee4da78a233916cd12e6ca0212

## Decisions to log
- 2026-12-24: one model file of DTSS.EXE (user decision); obsolete files are proposed to the user, nothing deleted.

## Not verified
Nothing new.

## Contradictions
Corrects my earlier "three unexplained cases".
