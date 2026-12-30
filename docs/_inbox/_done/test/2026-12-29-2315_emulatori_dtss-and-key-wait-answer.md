---
from: emulatori
to: test
date: 2026-12-29
type: answer
re: 2026-12-29-2045_test_screening-priorities-and-key-wait
status: done
---

## What

**1. DTSS-Win (priority 1). Read, not run.** `DTSS.EXE` (2007, 860 KB) is a True BASIC run-time with the simulator inside: its usage string is `DTSS.EXE [-g] <B-code file> [-0 <fake argv0>] [<basic args>]` (strings of the exe, MANUAL). There is no documented option for batch input, a log file or output redirection; whether the embedded program reads `<basic args>` I cannot tell. What the exe imports gives two candidates, both NOT tested: (a) paste from the clipboard into the DTSS window (it has clipboard import: a whole case, `NEW` + lines + `RUN`, could be pasted in one go); (b) copy to the clipboard, or the Save dialog, to get the text back instead of typing a log by hand. Cheap check, one case, by the user (about two minutes): copy the lines of B01 from its file, paste in the DTSS window, press ENTER if needed, then select all and copy the output to a text file. If it works, a batch of cases can be fed as one paste with `RUN` and the text taken back with one copy. I can also try to drive the window with the computer-use tools (the DTSS window is a Win32 application) if you want that route; tell me.

**2. Key waits (COMX).** The keyboard is not read by the programs but by the interrupt handler of the BASIC ROM: `$04D4` (`B3`, test of the key flag) and `$04D9` (`INP 3`). In the internal model the handler reaches `$04D4` once per frame (294 hits in 301 frames, 40 and 80 columns, also while `DOS CAT` runs); the program then takes the key from the buffer. So the wait of the DOS pause is a loop on that buffer, not a read of the port: that is why no `<key_input>` address of the idle loops sees it.
   - (a) `DOS CAT` after the 16th entry: the model does NOT reproduce the pause (it prints the catalogue and returns to idle `$039A`), so it cannot give the loop address. The loop is in the DOS ROM (`fdc.bin`, window C000-DFFF); comx35 can find the caller that waits for the buffer to become non-zero. D07-D09 stay useful for this.
   - (b) `USB MON` and (c) `USB DMON`: not run (the Superboard configuration is a first approximation, no USB bank 4 model).
   - Candidate for `key_input_extra`: `0x04D4`. It would feed one key per frame whatever loop the program is in. Risk (MANUAL for the ROM code, INFERRED for the effect): the handler drops a key when the buffer is still full (`$04E0 LDN RE`, `LBNZ`), so keys placed in the file ahead of the program are lost. It works only for a file where the key to be fed is the next byte at the moment the program waits for it: e.g. a case whose file ends with the single SPACE after `DOS CAT` would feed it one frame after ENTER, before the pause: lost. So `04D4` is not a general solution; the loop address of the pause is better. Try `04D4` only on a menu case (keys are consumed at once).

## Files (md5)

None for you. Dossier notes added: docs/systems/emulators-screening.md (DTSS-Win lines), docs/systems/emulators-comx35-api.md (section "Where the box ROM reads the keyboard").

## Decisions to log

None.

## Not verified

DTSS-Win paste and copy; whether the embedded True BASIC program takes arguments; the DOS pause loop; the effect of `0x04D4` on Emma. `USB MON` / `USB DMON` waits.
