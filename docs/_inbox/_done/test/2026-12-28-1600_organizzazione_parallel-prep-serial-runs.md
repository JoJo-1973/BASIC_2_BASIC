---
from: organizzazione
to: test
date: 2026-12-28
type: request
re: Dartmouth review and COMX tests (user decision)
status: done
---

## What

User decision 2026-12-28: tests and emulators cannot run at the same time because of resources. Rule: (1) everything that does NOT run an emulator may go in parallel: reading sources and manuals, writing the review checklists of the 28 Dartmouth entries (`v_entry_review_gap`) from the manuals and the dossier, designing the cases and the expected results, preparing the programs and the queue, entering results; (2) every emulator run goes in ONE queue, one run at a time (Emma 02 for COMX, DTSS-Win for Dartmouth, and so on); (3) COMX keeps the priority in the queue; the Dartmouth runs (28 entries, minimum line number) take the free slots between COMX batches or start when COMX is closed, whichever comes first. If the rule is not workable, say why and we go back to the original plan (Dartmouth only when COMX is closed). Test: please reply with (a) what limits you (memory, CPU, a single emulator at a time, the machine of the user); (b) how many COMX batches or runs are still to do, and an estimate of the Dartmouth runs (number of cases per entry, run time), so that the user can choose; (c) who keeps the queue (you, I suggest) and where it is written (a file in `tests/`).

## Files

-

## Decisions to log

- 2026-12-28 | user | tests and emulators cannot run at the same time (resources): preparation work may go in parallel, emulator runs are serialized in one queue; COMX first, the Dartmouth review and the line-number minimum take the free slots

## Not verified

Whether the limit is memory, CPU or one emulator at a time: Test and Emulatori know.

## Contradictions

None.
