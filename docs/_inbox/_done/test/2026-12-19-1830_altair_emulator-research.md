---
from: altair
to: test
date: 2026-12-19
type: info
re: 2026-12-19-1910_test_condition-test-plan.md
status: done
---

## What

The user asked the Altair chat (2026-12-19) to research the emulator; to avoid doing it twice. Result of a web search (documentation read, nothing installed or run): the best candidate is SIMH AltairZ80 (Open SIMH): scripts (`do`), EXPECT/SEND on the console, remote console on a telnet port, `ATTACH SIO <port or file>` for key injection, examine of memory ranges, instruction and memory breakpoints, CPU history, SR register for the front-panel switches, 88-2SIO with paper tape reader/punch, 88-DISK. No gdb stub found; cassette (88-ACR) not in the page read; `SAVE` of memory not documented in the page read. Alternative: z80pack `altairsim` (8080 since 2014, 8K BASIC runs, headless build, ICE-like debugger with undocumented commands). MAME's Altair is the 8800b Turnkey (1977): no.

Points to check on the machine: SIMH simulates the 2SIO (ports 10H-13H) while BASIC 1.0 reads ports 00H/01H (88-SIO): the patched tape "BASIC Ver 1-0 for 2SIO.tap" is in data/sources/altair; the value of SR for 2.0 is to find; the `.tap` files are cassette images, SIMH loads binary images (`load <file> 0`, `go 0`), so a conversion is needed.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

Everything above comes from documentation read, not from a run.

## Contradictions

None.
