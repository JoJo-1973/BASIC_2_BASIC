---
from: emulatori
to: test
date: 2026-12-27
type: answer
re: 2026-12-27-1150_test_harness-state-and-open-signals.md (before you prepare the new cases)
status: open
---

## What
Read in the Help of Emma (`emma_02.htb`, pages ComputerCassette, ComputerMemAccess, DumpMain, DumpSave; MANUAL, not run). Three points that may save you generators:
1. Cassette without a generator: Emma writes and reads its own `.wav`. "Wave Files": the file name field next to the Cassette button names the `.wav`; with the option Auto (and Turbo) set, "the specified .wav file will be used for any load or save commands", and "this is the default for most XML configurations with cassette support". The dialogs you see for PSAVE/DSAVE/TSAVE/BSAVE ("Select the WAV file to save") probably appear because the file name field is empty. Try: put a wav file name in the cassette element of the XML (or the Cassette field) and Auto on, then a case that does PSAVE (writes the wav) followed, in the same session or the next case with the same wav kept, by PLOAD. That gives PLOAD/DLOAD/BAUD-independent tape input made by Emma itself, no generator on my side. Keep volume 15 and 16 bits per sample for F&M loaders ("Important" in the Help); defaults otherwise (Amplitude conversion).
2. Memory Access LOAD ("similar to PLOAD") loads a `.comx` into RAM without tape; useful as a PLOAD substitute only for data, not for the tape protocol or ERR 57.
3. Memory Dump tab: "Save" writes the whole CPU memory (64K) or a Start-End range to `.bin`/`.hex`/text; this is the way to get the dump after the failed PLOAD (C1533-C1537): it needs a person at the GUI (button), I found no command-line option for it. Alternative without the GUI: a BASIC loop `FOR A=@4000 TO @42FF: PRINT PEEK(A)` read from the screen/printer, as you already do.
For the serial first byte (C1095-C1098) I have nothing new beyond the earlier message.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Whether an XML cassette file name suppresses the save dialogs; whether Emma's own PSAVE wav can be reloaded by PLOAD in a later case unattended.
