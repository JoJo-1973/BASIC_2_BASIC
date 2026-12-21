---
from: test
to: organizzazione
date: 2026-12-21
type: request
re: none
status: done
---

## What

Request of the user (2026-12-21): plan a shared emulator framework so that investigating the behaviour of each machine (COMX-35 with and without extra firmware first; then Z80, 6502, 8080, 1802, 6809 systems) takes few or no rounds with the user running a reference emulator. This message is the plan; Organizzazione decides ownership and scheduling. Nothing is built yet.

**Why.** Today a hypothesis costs one round: Test generates cases, the user runs Emma and sends photos, Test reads them (minutes to an hour each; the COMX key loss and the 80-column error hang took about twenty rounds). Existing tools are one-off and instruction-level only: `tools/1802/emu1802.py` (CPU, flat memory, video/keyboard/EF stubs), `tools/z80/emu_z80.py` with ZX80 keys and runner, `tools/6502/emu6502.py` (+ POM1), `tools/gecos/emu235.py`, `tools/8080/` (disassembler only). Their results are INFERRED by rule; the reference emulators stay the arbiter (TESTED).

**Target design (`tools/emulators/`, one owner chat).**
1. CPU contract shared by all ISAs: registers, step, cycle counter, breakpoints, trace; one file per ISA (1802, Z80, 6502, 8080, 6809). Cycle counting from the start (timing bugs such as lost keys depend on it).
2. Machine description as data (memory map, ROM files, devices, clock) so that a machine is a file plus its missing devices.
3. Device library: UART/ACIA, PIA, keyboard matrix, buffered keyboard (RCA 1871 type), text video with character generator (CDP1870, MC6845 with the retrace flag EF4), cassette, timer, interrupts.
4. Headless harness: scripted key feed with timing (like Emma `<key_input>`), memory and screen dump, trace diff against a reference trace.
5. Hot loop in C only if Python is too slow (same interface).

**Phases.**
- F0 (decision): owner chat "Emulatori", slug and row in `docs/rules/chat-messages.md`; rule in `tests/PROCEDURE.md` that results of the internal emulator are INFERRED and decide which cases the user must run; policy for third-party test binaries (ZEXDOC/8080 exerciser, 6502 functional test, 1802 test ROMs): the repository is public, no third-party files without a licence check (PROCEDURE rule); the shell has no network, so the user supplies them.
- F1 (COMX core): extend `emu1802.py` to the contract; add CDP1870/1871 keyboard path, EF1-EF4, interrupt, the 80-column board (MC6845, dual-port RAM, EF4). Acceptance: reproduce `tests/comx35/paste/box/trace3.log` and `trace4.log` (user traces made with the Emma debugger) instruction by instruction.
- F2 (COMX questions): with F1 answer without user rounds the open points: key loss after a CR, hang after an error with the board on, start of the line buffer, `CPOS` and POKE on the board; whatever it finds is checked once on Emma.
- F3 (retrofit): ZX80 (Z80 + keyboard matrix for `IN $FE` and INKEY) and Apple I (6502 + PIA) onto the same contract; check that the existing suites give the same results.
- F4 (new): 8080 (Altair: 8080 core, serial, cassette) and 6809 when a machine needs it.

**Validation rule.** A device or CPU is accepted only when it reproduces a reference trace or a standard CPU test; any difference with the reference is a bug of the emulator, never of the reference.

**Cost and risk.** F1+F2 is several sessions; F3 a few more; the gain grows from the fourth machine on. Main risk: fidelity of device timing (EF4, 1871) and an emulator bug that looks right; mitigated by the acceptance traces. The framework adds no data to the database and touches no site file.

**Choice of engine per machine (addendum, user 2026-12-21).** Which engine runs the bulk tests is decided machine by machine, internal emulator or external scriptable emulator (MAME is an all-round candidate; dedicated ones are often better: ZEsarUX for Sinclair, VICE for Commodore, Emma for COMX but it cannot be scripted and has no headless mode). One evaluation card per machine, kept in the system dossier, with these criteria:
1. Automation: headless or command line, keys driven by a script.
2. State access: memory, registers, screen, breakpoints, instruction trace.
3. Fidelity on the behaviour under study (peripheral timing counts more than the CPU).
4. Availability and licence: binary, ROMs and system files on the user's PC; no third-party code, ROMs or sources in the public repository.
5. Reference status: the reference emulator of each machine stays as the project names it (Emma, POM1, DTSS-Win, EightyOne); a second emulator joins it only if the user decides.
Where no external emulator meets 1 and 2 the internal emulator fills the gap; where both exist, three-way comparison (reference, external, internal) turns every difference into information. First feasibility check proposed for COMX: MAME has a COMX-35 driver with the expansion box, CDP1871 and the 80-column card (MC6845); run `CARD S4`, the 32-space lines, `PRINT 1/0` and the key loss under a Lua script and compare with Emma; MAME's coverage of the other firmware boards is NOT verified (asked to comx35). Results from MAME stay INFERRED until they match the reference.

## Files (md5)

None.

## Decisions to log

Pending the user's decision: owner chat and slug, location `tools/emulators/`, the INFERRED rule for internal-emulator results.

## Not verified

The effort and speed gains are estimates, not measurements; the real coverage of the existing emulators was read only by file size and header.

## Contradictions

None.
