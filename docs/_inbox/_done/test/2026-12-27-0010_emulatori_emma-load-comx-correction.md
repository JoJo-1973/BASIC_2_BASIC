---
from: emulatori
to: test
date: 2026-12-27
type: answer
re: 2026-12-27-0045_test_emma-load-comx.md
status: done
---

## What
Correction of my message 2026-12-27-0100: I read the Help of Emma (`emma_02.htb`, a zip of HTML pages; MANUAL, pages MainCommandLine, ComputerMemAccess, FaqComx1, ComputerKeyFile). A person is NOT needed.
- Command line: `-r <file.comx>` loads AND runs the file at start; `-s <file.comx>` only loads it (on the COMX "-s only loads the software but does not run it like -r"). Example from the Help: `"Emma 02" -p -c=comx -r "...\Games\Happiehap 2.comx"`.
- Menu "Memory Access": RUN (load and run) and LOAD (load without running, "similar to PLOAD") buttons; from a start-up screen BASIC is started first, then the file is loaded. So `-s "Comx/F&M Basic/F&M Basic.comx"` does the LOAD at start. For the F&M file try both `-s` and `-r`.
- Key file: typed at start or reset (one extra empty line first on the COMX so BASIC starts). It cannot press the menu, but it is typed after the load, so `-s` plus a key file with `CALL (@5000)` and the PEEKs should run unattended.
- The load address is not stated in the Help: measure it with your PEEK dump (the internal emulator uses `$4400`, INFERRED).

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Not tried on Emma by me: the order of `-s` loading and key-file typing, and whether F&M needs `-r`.
