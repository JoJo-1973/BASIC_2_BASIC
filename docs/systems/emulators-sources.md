---
owner: chat "Emulatori"
scope: open questions, existing internal tools, reference traces and backends of the emulator framework; framework decisions are in emulators.md
status: draft
last_review: 2026-12-21
cap: 15 KB
---

# Emulators: open questions, tools and traces

Framework, decisions and phases: [emulators.md](emulators.md). Results: [emulators-results.md](emulators-results.md).

## 1. Open questions

| Question | Blocks | Who can answer |
|---|---|---|
| MAME and the COMX-35: the source of `src/devices/bus/comx35/` has the expansion box, the 80-column card (MC6845), disk controller, thermal printer, printer and RAM cards; no device found for Superboard/USB, F&M switchboard or plotter (partial reading, not proved). Not checked: ROM names and sets, fidelity of the 80-column card (keyword mode, Reset), speed. | MAME card for the COMX-35 | feasibility run of F2 on the PC |
| Is Python fast enough for the 1802 with video and keyboard timing? | decision on a C core | first F1 measurements |
| Debugger settings (breakpoints) of the Emma traces were not recorded. | exact start point of each acceptance run | the user |

## 2. Analyses and sources

Existing internal tools (owners as in `docs/rules/files.md`; sizes at 2026-12-21):

| File | What | State |
|---|---|---|
| `tools/1802/emu1802.py`, `handlers1802.py`, `dis1802.py` | 1802 CPU, flat memory, video/keyboard/EF stubs; disassembler | current, to extend in F1 |
| `tools/z80/emu_z80.py`, `zx80_keys.py`, `zx80_runner.py` | Z80 CPU, ZX80 keys and runner | current, retrofit F3 |
| `tools/6502/emu6502.py`, `apple1.py`, `pom1_tcp.py` | 6502 CPU, Apple I images; driver of POM1 over TCP | current, retrofit F3 |
| `tools/8080/dis8080.py`, `mklst*.py` | 8080 disassembler and listings, no emulator | F4 |
| `tools/emulators/ge235/` (`emu235.py`, `run_basic.py`, `run_suite.py`) | GE-235 emulator and BASIC runner (test emulator for Dartmouth; shims in `tools/gecos/`) | chat `ge235`, inside `tools/emulators/` |

Backends that import emulator modules by path (to keep working at the retrofit): `tools/testsuite/backends/apple1.py` (`tools/6502`: `emu6502`, `apple1`, `apple1_images`, `runsuite`) and `zx80.py` (`tools/z80`: `emu_z80`, `zx80_keys`, `zx80_runner`, `zx80_tokenize`); the COMX and Dartmouth backends import none, and nothing imports `tools/1802`.

Reference traces for F1 (user-made with the Emma debugger, kept unchanged in `tests/comx35/paste/box/` by Test): `trace3.log` (hand-typed `card s4`, then `0 1 2 3` in 80 columns, starts at `04D9: INP 3`, 15 reads, no key lost: best keyboard-path acceptance) and `trace4.log` (activation of the board to `:012345678`, breakpoint at `C10C`). `trace.log` is the 80-column idle loop at `C10C`; `trace2.log` the 40-column wait loop at `039A`. The keys lost in key-file sessions never reached `INP 3` and are in `B26-screen/results/` (C1206-C1247).

## 3. Data and generators

None: no database data, no id block, no generator. Tests: the acceptance traces above; the suites stay in `tests/` (owner chat "Test e verifica esempi").
