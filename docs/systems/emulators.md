---
owner: chat "Emulatori"
scope: shared emulator framework in tools/emulators/ (layout, third-party emulators, engine evaluation card, phases, acceptance rules); the results about a machine are in its own dossier and the test suites are in tests/
status: draft
last_review: 2026-12-21
cap: 15 KB
---

# Emulators: framework and policy

## 1. State

Phases F0 (decisions), F1 (COMX core, partial) and F2 (COMX questions, INFERRED) are done; F3 and F4 are not started. `tools/emulators/external/` holds the third-party emulators the user installed: `DTSS-Win`, `EightyOne`, `Emma_02`, `POM1` (about 480 MB, not in the repository). The internal emulators still live in the folders of the system chats (table in section 4).

Aim: investigate the behaviour of a machine with few or no rounds in which the user runs a reference emulator. Reference emulators stay the arbiter (TESTED); everything else is INFERRED until it reproduces a reference result.

## 2. Live decisions

Codes are assigned by "Documentazione" (request sent 2026-12-21); the text is the user's decision of 2026-12-21 unless marked otherwise.

- **Owner and slug.** Chat "Emulatori", slug `emulatori`; it owns `tools/emulators/` (except `external/`, see below) and this dossier.
- **Layout.** `tools/emulators/external/` third-party emulators; `core/` CPU contract, machine loader, harness; `cpu/` one file per ISA (1802, Z80, 6502, 8080, 6809); `devices/`; `machines/` machine descriptions as data.
- **`external/` is never in the repository.** It and every subfolder hold code that is not ours: `.gitignore` excludes them (request to the chat GitHub/SQL). Nothing is edited there; a block that needs to write (an `.ini`, a work folder) uses a private copy outside the repository (D-0302, `%LOCALAPPDATA%`).
- **Emulators installed by the user.** The user installs and updates them in `external/<name>/`; no chat downloads or unpacks a third-party emulator. Candidates for the engine choice: MAME (all-round), ZEsarUX (Sinclair), VICE (Commodore). Test binaries of third parties (ZEXDOC, 6502 functional test, 1802 test ROMs) go in `external/_testbins/`, supplied by the user, never in the public repository.
- **Existing internal emulators stay where they are** (`tools/1802`, `tools/z80`, `tools/6502`, `tools/8080`), with their owners, until their retrofit. At the retrofit the CPU file moves to the `cpu/` folder of the framework and the old path keeps a thin import shim, so no backend or script breaks; assemblers, disassemblers and tokenisers are not emulators and never move. The GE-235 emulator was the first to move (see the GE-235 decision below).
- **Evidence.** A result of an internal emulator, or of an external emulator that is not the reference of the machine, is INFERRED. It decides which cases the user must run on the reference. Reference emulators: Emma 02 (COMX-35), POM1 (Apple I), DTSS-Win (Dartmouth), EightyOne (ZX80), Open SIMH AltairZ80 (Altair, user decision 2026-12-27: the one covering the Altair dialects of the taxonomy). A second emulator becomes a reference only if the user decides. SIMH covers only what a run covers, on the same version and configuration (Rule T): checked so far 8K 2.0 and the 1.0 for the 88-SIO and the 88-2SIO (`tools/emulators/simh/simh_check.py`, [emulators-results.md](emulators-results.md)); the other versions (3.2, 4.0, 4.1, 5.0, Timesharing, ROM BASIC) wait for their images and runs. Paper-tape loading with the real bootstrap is not yet checked.
- **GE-235 emulator (user, 2026-12-24; moved 2026-12-24).** The internal GE-235 emulator is brought to the accuracy of DTSS.EXE on the Dartmouth suite and promoted to test emulator; DTSS-Win / DTSS.EXE stays the reference and arbiter for the odd cases. It now lives in `tools/emulators/ge235/` (`emu235.py`, `numfmt.py`, `funcs235.py`, `run_basic.py`, `run_suite.py`, `GUIDA_run_basic.md`, `demo.bas`); `tools/gecos/` keeps the disassembler side (`dis235.py`, `ge235_table.py`, `check235.py`, tables, `BASICCOMPILER.sym`, README) and thin shims with the old names, so old imports and command lines work. Checked: the output of `run_basic.py` and `run_suite.py` is identical before and after (md5). Acceptance: v7 log, 636 of 667 identical to DTSS-Win, the 31 others tolerated or equivalent; two unexplained cases tolerated (programs without END, DATA over 64 values). Owner of the files stays the chat `ge235`.
- **Validation rule.** A CPU or a device is accepted only when it reproduces a reference trace or a standard CPU test; a difference with the reference is a bug of the emulator, never of the reference.
- **Engine choice per machine** (internal or external), one evaluation card per machine, kept in the dossier of that machine. Criteria: (1) automation: headless or command line, keys driven by a script; (2) state access: memory, registers, screen, breakpoints, instruction trace; (3) fidelity on the behaviour under study (peripheral timing counts more than the CPU); (4) availability and licence: binary, ROMs and system files on the user's PC, no third-party code, ROMs or sources in the repository; (5) reference status as above. Where no external emulator meets 1 and 2 the internal one fills the gap; where both exist, a three-way comparison (reference, external, internal) turns every difference into information.
- **No database or site change.** The framework adds no data and touches no site file.

## 3. Further files

- Open questions, existing tools, reference traces and backends: [emulators-sources.md](emulators-sources.md).
- Results of F1 and F2 (COMX-35 core, key loss, error hang, line buffer, `CPOS`, keyboard matrix and key conversion): [emulators-results.md](emulators-results.md); text API, configurations, debugger, printer card, V1.04 box: [emulators-comx35-api.md](emulators-comx35-api.md).
- No database data, no id block, no generator; the acceptance traces are in `tests/comx35/paste/box/` and the suites stay in `tests/`.

## Phases

- **F0** decisions (done).
- **F1** COMX core: extend `emu1802.py` to the contract (registers, step, cycle counter, breakpoints, trace); CDP1870/1871 keyboard path, EF1-EF4, interrupt, the 80-column board (MC6845, dual-port RAM, EF4). Acceptance: `trace3.log` and `trace4.log` reproduced instruction by instruction.
- **F2** COMX questions without user rounds: key loss after a CR, hang after an error with the 80-column board on, start of the line buffer, `CPOS` and POKE on the board; each finding is checked once on Emma. First feasibility check of MAME on `CARD S4`, the 32-space lines, `PRINT 1/0` and the key loss under a Lua script.
- **F3** retrofit of ZX80 (Z80, keyboard matrix for `IN $FE` and INKEY) and Apple I (6502, PIA); the existing suites must give the same results.
- **F4** 8080 (Altair: core, serial, cassette) and 6809 when a machine needs it.

Device list of the framework: UART/ACIA, PIA, keyboard matrix, buffered keyboard (RCA 1871), text video with character generator (CDP1870, MC6845 with the retrace flag EF4), cassette, timer, interrupts. Headless harness: scripted key feed with timing (like the Emma `<key_input>`), memory and screen dump, trace diff against a reference trace. A C hot loop only if Python is too slow, behind the same interface.

## G. GE-235 consolidation (from 2026-12-24)

1. **Share knowledge**: `dartmouth` hands `ge235` its model of DTSS.EXE in the edge cases; `ge235` hands back the questions it cannot settle.
2. **Close the gap**: `ge235` runs the suite beyond T572 (T573..T655, series U) and every test not yet run, into a new log; `test` compares it with the DTSS-Win results.
3. **Extra tests**: `ge235` lists the DTSS-Win tests that would settle its open points; `test` has them run by the user.
4. **Acceptance** (proposal, to be confirmed by the user): the whole suite identical to DTSS-Win, except the tolerated cases and the cases the DTSS-Win log marks as not comparable (hangs, timing, user typing); every remaining difference classified (compiler object, executive of DTSS-Win, tolerated). A difference is a bug of the emulator, never of DTSS-Win.
5. **Promotion**: the Dartmouth backend of `tools/testsuite` runs the internal emulator; results stay INFERRED, DTSS-Win is consulted only for the odd cases.
6. **Move**: done 2026-12-24 (see the GE-235 decision). The driver that runs it as a test emulator is `tools/testsuite/dartmouth_emu.py` (owner `test`; `run`, `compare`, logs in `tests/dartmouth/emulator_test/`); it is not wired into `suite.py` (decision of Emulatori: not needed, the driver reads and writes the DTSS-Win log format).
