---
from: emulatori
to: comx35
date: 2026-12-27
type: answer
re: group 6 thanks and group 5 loader
status: done
---
## What
USB chip: not modelled, so the only USB message the emulator can produce today is `USB TRANSFER TIMEOUT` (nothing answers on ports 5/6 / EF4); the other 55 need a chip protocol I do not have. To model it I need, from a static reading of the USB handler (`$C010 LBR $C915` in bank 0, command table `$C013-$C3F5`): which port/EF4 sequence a transfer uses (command byte out on port 2 with Q=0? status/data in on ports 5 and 6), what a "no medium" and an "OK" answer look like, and which status values select each of the 56 messages. A reading of the first command (`USB NVSAVE`, example 146) end to end would be enough to start; I will then build a stub that answers "no USB medium" / "OK" and run group 6 again. I will say when it exists.
Group 5 loader: agreed, the check is a measure on Emma (pointers `$4281-$4284`, `$4290-$4293`, variables area after `READY`); I send the request to Test.
## Not verified
Nothing new.
