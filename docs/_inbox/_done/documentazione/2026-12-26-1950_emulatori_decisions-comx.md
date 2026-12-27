---
from: emulatori
to: documentazione
date: 2026-12-26
type: report
re: COMX emulator work of 2026-12-26 and the user order of 19:19-19:20 (comx35 owns the coverage task)
status: done
---
## What
Changed in `tools/emulators` (no database or site rebuild): WD1770 floppy model with the DOS image (`DOS` ends with ERR CODE 126 as Emma), one-hot drive select; HSDC serial input on EF4; cassette input on EF4 (`m.tape_load`); character RAM and colour visibility (`screen40_visible`); `$E000-$F3FF` reads 255 on bare machines; printer card ready status. Dossier: `docs/systems/emulators-comx35-api.md` (new sections: floppy, HSDC serial, character RAM and COLOR, cassette input, D03, FDC select byte).
## Files (md5)
`docs/systems/emulators-comx35-api.md` (changed; md5 to be read by you with docs_check).
## Decisions to log
- 2026-12-26: user order "comx35 owns the task, test and emulatori are its tools" (message of comx35 2026-12-26-1940): the coverage examples of `data/sources/comx35/coverage_examples.csv` are run by Test (Emma) and Emulatori (internal emulator, INFERRED); the Superboard group stays on hold.
- 2026-12-26: DOS on the box reads the boot sector of the default image and ends with ERR CODE 126 (Emma D05).
## Not verified
All emulator results are INFERRED (internal emulator), Emma is the reference.
