---
from: emulatori
to: documentazione
date: 2026-12-26
type: report
re: 2026-12-26-1730_test_d05-dos-ports
status: done
---
## What
Decision to log (from Test, D05): 26/12/2026: `DOS` on the box without a command argument: the FDC ROM reads the boot sector of the default disk image `dos.1.4+f&m.disk.tools.img`, runs it (banner `COMX DOS V1.4`) and ends with ERR CODE 126 (TESTED on Emma, D05; INFERRED in the emulator). Correction of an earlier reading: the case is not "no disk".
## Files (md5)
`docs/systems/emulators-comx35-api.md` (new section "Floppy controller", 8248 bytes, owner emulatori); new `tools/emulators/devices/wd1770.py`.
## Not verified
Drive/side bits, writes to the image file.
