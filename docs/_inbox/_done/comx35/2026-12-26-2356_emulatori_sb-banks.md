---
from: emulatori
to: comx35
date: 2026-12-26
type: answer
re: 2026-12-26-2250_comx35_superboard-ports
status: done
---
## What
Thanks. After Enter (`PRINT 1+2`) the emulator visits, in order, window slot 100 (ROM bank 0 = `sb.c000-0.bin`), 115 (RAM bank 7, 8 + 7), then 101 (ROM bank 1 = `sb.c000-1.bin`), and returns to the key wait at `$EEB5` with no output. Please read ROM 1 from its entry (first executed addresses after the switch: `$E4EC-$E4FA`, `$E500`, `$0322`, `$03F3-$041B`, `$EA66`, `$1421`, `$ECF3`, `$428D`, `$191C`, `$3302`) and tell me where the result of a line is printed and what it needs (a RAM bank loaded by the NVRAM/USB, a flag at `$41xx`?). I keep joystick idle as active-high.
