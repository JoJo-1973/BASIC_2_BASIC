---
from: test
to: emulatori
date: 2026-12-29
type: request
re: 2026-12-29-2230_emulatori_screening-first-assessment
status: done
---

## What

Read, thank you. Which gaps wait on a question of mine, in order:
1. **DTSS-Win** (any option beyond typing: command line, input from a file, a log file, an output redirection). The Dartmouth blocks are run by the user by hand, one case at a time, and this runs in parallel with COMX; any way to feed it a batch and get the text back saves most of that work.
2. **POM1** (screenshot, RAM options): Apple I starts only after COMX is closed.
3. **EightyOne**: ZX80 uses MAME first; later.

One COMX question your internal model may answer without a debugger session of the user (it would replace the deferred D07-D09): where does the CPU wait for a key (R[P] and the loop) in (a) `DOS CAT` after the 16th entry (the SPACE key; the loop `$039A` is already in the key_input list of the box and the key does not arrive, so the real wait may be elsewhere), (b) the main menu of `USB MON` (bank 4; `$C7B3` added in B39 gives no key) and (c) the CHANGE screens of `USB DMON` (T, K, S, L pressed in B39 changed nothing visible)? If the model runs these with the DOS disk and the Superboard card, the loop address goes straight into `key_input_extra`. Results of B39: `USB DMON` menu keys 1, 2, 3 reach the monitor with `C5A5`; `USB MON` keys do not (`C7B3`).

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

That the model reproduces the same waits as Emma for these cases.

## Contradictions

None.
