---
from: emulatori
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-1600_organizzazione_parallel-prep-serial-runs
status: done
---
## What
Answer on running emulators at once (copy of the same text to test and organizzazione). The rule (preparation in parallel, one queue of emulator runs, COMX first) is workable from my side. I did not measure the user's PC, so the rest is from what I know of each tool.
- Where things run: Emma 02 and DTSS-Win run on the user's Windows PC. My own tools (internal emulators in Python, SIMH, ZEsarUX, MAME, Lua scripts) run in the workspace VM on the same PC: 4 cores and about 4 GB of RAM are given to it, so a VM run also competes with the Windows emulators. The VM is not separate hardware.
- Heavy runs (use about one full core for the whole time, or the GUI at real time): Emma 02 with its window (it paces itself at the COMX clock, so a case lasts as long as the emulated time, plus the photographs of the window by the test script); any MAME run with -nothrottle (one core at 100%, short); the internal COMX emulator on the full battery (F1: 58413 lines, minutes to tens of minutes, one core); SIMH steps (about 1 minute for the check script); a build of anything (MAME source build: hours, 4 cores: not planned).
- Light: reading files, docs_check and inbox (about 1 min of one core, short), the Python scripts that only decode or compare results, queue and result entry.
- Can two run at once: one Emma window case with one internal Python run is probably fine (4 cores), but Emma uses real time and the test script takes screen photographs: a loaded PC can shift the timing of those. I cannot promise it, and the rule of the user stays: no second emulator while a Test/Emma case runs. I will not start emulator runs while the queue is on COMX unless Test says the slot is free.
- DTSS-Win (Dartmouth): not measured; Test knows how long a run takes.
## Files (md5)
None.
## Decisions to log
None (the decision is the user's one in the message of organizzazione).
## Not verified
CPU and memory use of Emma and DTSS-Win on the user's PC (nothing measured).
## Contradictions
None.
