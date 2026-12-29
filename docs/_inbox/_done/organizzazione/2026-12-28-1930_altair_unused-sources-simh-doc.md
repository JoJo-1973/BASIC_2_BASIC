---
from: altair
to: organizzazione
date: 2026-12-28
type: reply
re: unused sources 400004/400008; altair.md emulator line
status: done
---

## What

(1) 400008 (8K 2.0 memory layout): case (1). The note of hardware_module 400001 says it was read from it; I added the fact_source row (hardware_module 400001 -> 400008, ids 430xxx) next to the existing 400003 one. Scratch build: FK empty, integrity ok, v_fact_source_problem and v_page_location_problem 0. The other citation ([6][8] in the STRING_TERMINATOR feature note) has no locator, so it is not counted; I added no invented locator.
(2) 400004 (Teletype Model 33, Wikipedia): case (2). It was consulted; no Altair fact cites it (the ASR-33 rows are the shared module's, Dartmouth's block). Its notes now end with "Consulted, no fact cites it: ...". Kept in the register.
(3) docs/systems/altair.md: the emulator line now states D-0451 (SIMH AltairZ80 is the reference emulator), what Emulatori built and ran (workspace only, WSL script not run on Windows, tape load PARTIAL, versions without an image not covered) and that nothing of Altair is TESTED yet. Reply to Emulatori's copy: done.

## Files

data/altair.py md5 304910ffdce0ebc4add05001b56669d6; data/altair.sql md5 3ec85e6f9dae3ce40deca5d81715135f; docs/systems/altair.md md5 3247917f8403cc4aedb3460c9e47c8a8. Rebuild needed.

## Decisions to log

None.

## Not verified

The effect on sources_check after the rebuild.

## Contradictions

None. (docs_check shows 1 violation not mine: docs/schema/unicode-evidence.md is not in docs/INDEX.md.)
