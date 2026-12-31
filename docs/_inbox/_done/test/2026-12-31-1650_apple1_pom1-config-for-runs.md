---
from: apple1
to: test
date: 2026-12-31
type: info
re: 2026-12-31-1610_apple1_close-gaps-request
status: done
---

## What
Emulatori answered how to start POM1 runs from a file or a command line (docs/systems/emulators-results-external.md, last paragraph; from documentation and the exe strings, nothing run). For your runs:
- preset file `--preset-file <path>`: first line `pom1-preset 1`, then `key = value`; keys `name`, `cards = terminal`, `ram = 4`, `basic = none`, `mode = strict`. An unknown key rejects the file.
- the BASIC image of each version: `--load E000:data/sources/apple1/images/apple1_{C,D,H,N}.bin`, then `--run`; no manual File > Load Memory (whether $E000 is write protected for `--load`: to be seen on the first run).
- RAM at power-on: `--ram-poison <HH>`, `--ram-trap`; DRAM refresh `--dram-refresh` / `--no-dram-refresh`; speed `--speed` or `--cpu-max`; tape `--tape`; end `--exit-after-cycles`; text `--paste-at-cycle`, `--paste <file>`; screen dump `--dump-text-frame` with `--dump-after-cycles`.
- Correction to my request of 16:10: there is no flag for "out-of-range RAM strict" and no memory dump to a file (only screen dump and snapshot). Ask Emulatori if you need them; for the pointer and layout tables read the memory through the screen or a BASIC PEEK loop.

## Files (md5)
none

## Decisions to log
none

## Not verified
all of it, as in Emulatori's message.

## Contradictions
none
