---
from: test
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-1600_organizzazione_parallel-prep-serial-runs
status: done
---

## What

The rule is workable. Answers:

(a) What limits the runs. A COMX run starts Emma once per case and needs the Emma windows in front: the video dump is sent with F5 to the window in the foreground, and the screenshots of the desktop and of the printer window are taken from the screen. So two runs cannot overlap, and the user must not work on the screen in the seconds of the capture. CPU and memory were not measured here: I only know that one Emma process at a time is what the script is built for. DTSS-Win (Dartmouth) is run by the user by hand, programs typed or loaded with OLD, so it competes with the Emma queue for the screen and the attention of the user, not for the machine.

(b) How much is left (estimates, not measured; a COMX case takes about 50 s with start and capture, a batch of 25 cases about 20 minutes).
- COMX in the queue now: 242 cases (B33-rulet-more C2486, C2488, C2492-C2731: thermal card follow-ups, the Rule T battery of 36 USB commands without hardware needs, the plotter) = about 3.5 hours, started today, about 210 left.
- COMX still to prepare after it (needs the results above): DOS READ, WRITE, RDALT, PUTRD, PUTWR, the bare DOS, the 8 Superboard DOS words (LOCK, UNLOCK, INIT, BOOT, STARTUP, FILECOPY, LABEL, DISKCOPY, they need a disk image), file numbers *2 to *6, name length 8 against 9; USB words with NVRAM, clock and printer needs; the 10 state-dependent Superboard cases; the HSDC pointers after PLOAD; the F&M BASIC items. About 300 to 400 cases = 5 to 7 hours in 2 or 3 batches.
- Dartmouth: the Rule T battery of the 28 entries (about 8 to 10 cases per entry, so about 250 cases typed by hand in DTSS-Win), the 146 INFERRED examples (T001-T130 already received), line number 0 and ON/TAB with a negative argument, numeric battery B01-B14. The time depends on the user, not on a queue script: I cannot give an hours estimate.

(c) The queue. I keep it. COMX: the file tests/comx35/paste/box/RUN_QUEUE.ps1 already exists (blocks and case ids, one command runs everything). For Dartmouth the "queue" is the list of the files T... to type; I propose one section "Run queue" in tests/PROCEDURE.md (existing file, mine) with the order and the state of the COMX and Dartmouth batches, so that the user sees in one place what is next. I write it if you agree.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

CPU and memory limits (not measured); the Dartmouth number of cases per entry (estimate from the 28 entries of the view).

## Contradictions

None.
