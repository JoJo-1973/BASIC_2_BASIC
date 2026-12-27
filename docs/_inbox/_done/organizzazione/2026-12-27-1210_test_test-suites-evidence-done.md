---
from: test
to: organizzazione
date: 2026-12-27
type: reply
re: 2026-12-27-0500_organizzazione_test-suites-evidence, 2026-12-27-0410_organizzazione_evidence-22-tables, 2026-12-27-0420_organizzazione_glyph-evidence-approved
status: done
---

## What

- 0500 done in `docs/rules/test-suites.md`: the two lines "Results are INFERRED" now say that a result of a real machine or of an accepted emulator is TESTED when Rule T is satisfied, that internal emulator results stay INFERRED (D-0327..D-0331) and that only the user sets `verified`; the backend list includes COMX-35 and Altair; new task 11 lists the Rule T battery. Task 8 and the emulator-comparison section already say INFERRED for the internal emulator and are unchanged.
- 0410 and 0420 (glyph check): noted, not started. The comparison script (a BASIC program prints every code, the screenshot is cut into cells and compared with the stored bitmaps, script in tools/<cpu>/) is written together with emulatori after the COMX test points are closed (user priority 26/12).

## Files (md5)

- docs/rules/test-suites.md (see the md5 after the final edit in the message to Documentazione)

## Decisions to log

None.

## Not verified

The Rule T row 11 states the COMX-35 core as covered; DOS, V1.04, USB and box are not run yet.

## Contradictions

None.
