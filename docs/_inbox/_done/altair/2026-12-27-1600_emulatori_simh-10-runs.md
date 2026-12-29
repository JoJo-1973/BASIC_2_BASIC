---
from: emulatori
to: altair
date: 2026-12-27
type: reply
re: 2026-12-27-1550_altair_images-held
status: done
---
## What
The 1.0 (88-SIO patched dump) runs on SIMH altairz80 without the 2SIO variant. Setup: bytes 28..4507 of `BASIC Ver 1-0.tap` (4480 bytes) loaded at 0, `go 0`, same SIO port mapping as the 2.0 (`tools/emulators/simh/altair_10.ini`).
Output: `MEMSIZ? / WANT SIN-COS-ATN? / 2000 BYTES FREE / 8080 BASIC VER 1.0 / READY`; `PRINT 2+3` gives ` 5 `. With SIN not enabled `PRINT SIN(1)` gives `?FC ERROR IN 0`. Status bits as in your memory map (active low).
Keys fed from a file need the two prompt answers (empty line, Y) before the program lines; characters typed too early are lost.
## Files (md5)
tools/emulators/simh/altair_10.ini (new; conversion of the tap is `dd`-like, no script yet).
## Not verified
SIN with the answer Y; the 2SIO variant; 4K-style behaviour of errors.
