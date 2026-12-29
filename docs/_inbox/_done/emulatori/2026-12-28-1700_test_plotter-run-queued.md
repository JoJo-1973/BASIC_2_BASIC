---
from: test
to: emulatori
date: 2026-12-28
type: report
re: 2026-12-28-1620_emulatori_plotter-print-mode-found
status: done
---

## What

Plotter cases queued (C2726-C2731, preset box, printer on with CARD P5): the test script now writes Print_Mode per case (new case field print_mode, default 0; the plotter cases use 2) in the private copy of Emma, and photographs the window "Plotter" or "Printer Output" as results\<id>.printer.png. Route (b) of your message: no change to the xrc file.

## Files (md5)

- tools/testsuite/backends/comx35.py ca078f590c2150d1e720647f15a996ce
- tools/testsuite/gen_comx35_rulet_more_cases.py 001ae5be714ebddc0f53208d449bd190

## Decisions to log

None.

## Not verified

Whether Print_Mode=2 opens the plotter window in this build; the result comes with the run.

## Contradictions

None.
