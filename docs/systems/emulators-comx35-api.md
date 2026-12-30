---
owner: chat "Emulatori"
scope: COMX-35 internal emulator as a tool: text API, configurations, debugger from a script, printer card, FDC stub, V1.04 box; results of the pilots against Emma; F1/F2 results are in emulators-results.md
status: draft
last_review: 2026-12-26
cap: 15 KB
---

# Emulators: COMX-35 API, configurations and device models

All results are INFERRED unless a line says TESTED. Framework, decisions and phases: [emulators.md](emulators.md). F1/F2 results and the board hang: [emulators-results.md](emulators-results.md).

## COMX text API (2026-12-25, INFERRED)

`tools/emulators/harness/comx_api.py` (request of `test`, 2026-12-25): `boot(board)` (cached boot, 4-10 s the first time), `type_line(m, text)` (keys fed when the CPU waits for one, as Emma; `{$hh}` is a raw code; stops when the CPU waits for a key or is halted in IDL with the interrupt off), `screen40(m)` and `screen80(m)` (24 rows as text and the cells with bit 7 set), `printed_text(m, since, width)`, `snapshot(m)` / `restore(s)` (`copy.deepcopy`; the machine uses bound methods, no closures, so a copy is independent), `is_halted(m)`.
- The 40-column screen is the CDP1869 page memory: writes to `$F800-$FFFF` are kept in `m.pmem` (write-only shadow; reads unchanged), row-major 40 cells per row; character RAM `$F400-$F7FF` in `m.cmem`. `$4000` and `$4200` are not the screen; the tokenised line is at `$42D0` (F2). The 80-column screen is the board RAM at `$D000` (80 cells per row).
- The console output stream: `m.printed` holds `(frame, 40|80, code)` at the entry of the ROM routine `$0258` (code in RF.1, TESTED by reading the registers) and of `$C24A` with the board (same register, INFERRED).
- A machine halted in IDL now lets the frames go on (before it never advanced).
- `PRINT 1/0` is reproduced: 40 columns `ERR CODE 8` then `READY`; with the board only the echo, no message, no READY (as on Emma). The F2 failure was the wrong key code of `/` (now `$5E`).
- `POKE(@4400,65)` is accepted (the F2 error came from the form `POKE @4400,65`, a syntax error, confirmed on Emma by `test`, C1296).
- Acceptance of F1 unchanged by these changes: 25049 consecutive lines, 37948 of 58413 with resynchronisation.

## COMX configurations and debugger from a script (2026-12-25, INFERRED)

- Machines without the box: `machines/comx35_bare_pal.json` (BASIC V1.03, `comx35.1.3.bin`), `comx35_bare_ntsc.json`, `comx35_hsdc_pal.json` (V1.04, `comix.1.04_hsdc.1.00_pal.bin`), `comx35_hsdc_ntsc.json`; made from the Emma files `bare-pal.xml`, `bare-ntsc.xml`, `pal_high_speed_direct_connect.xml`, `ntsc_high_speed_direct_connect.xml`. `boot(config=...)` in `harness/comx_api.py` takes `box`, `bare_pal`, `bare_ntsc`, `hsdc_pal`, `hsdc_ntsc`; the box and window parts of the machine are optional. Checked: all four boot to READY with the banners `BASIC V1.03`, `PAL BASIC V1.04` / `NTSC BASIC V1.04` and `HIGH SPEED DIRECT CONNECT V1.00`; `PRINT 1/0` gives `ERR CODE 8` then `READY` on `bare_pal`, `hsdc_pal` and `bare_ntsc` (not tried on `hsdc_ntsc`). Nothing is compared with Emma yet.
- Frame length: the PAL machines use the 5849 cycles fitted on the box trace (no trace of the machines without the box exists: assumed); the NTSC machines use 4723 (5906 cycles per 60 Hz frame at 2.835 MHz minus the 1183 that the PAL fit attributes to the DMA): INFERRED, not fitted. Not built: F&M BASIC, printer card and RAM card as separate machines.
- Breakpoints and write traps from a script: `m.add_break(addr, name)`, `m.add_watch(addr, name)`, `m.run_to_hit(max_frames)`, `m.hits` (frame, cycles, kind, address, name, D, RF). `python harness/comx_debug_sessions.py d01` replays the plan of D01 (`GOTO 999` with the board): C24A for the echo (LF, CR, LF), then `$108B` (`OUT 1,01`, slot deselected), then C24A with `E` of the message in RF.1, after which the CPU is halted in the empty window (IDL). This is what the F2 analysis predicted; it has NOT been compared with an Emma debugger run (D01 is not run yet by the user). D02 (POKE) is obsolete (see above); D03 and D04 are not replayed.
- EF4 of the board (item 9 of `test`): not fitted. Reason, from the earlier F1 work: the Emma debugger traces collapse the wait loops and, as far as I read them, carry no cycle counts, so the display-enable waveform cannot be read from them. A new capture that keeps the loops would be needed.
- F1 acceptance after these changes: unchanged (25049 consecutive lines, 37948 of 58413 with resynchronisation).

- `printed` (console output capture) and breakpoint hits count an instruction only when it runs: a step that takes the interrupt at `$0258` no longer counts a second arrival. Before the fix the stream could hold a doubled character (case C119: `8 PPRINT`); the screen memory was never affected (INFERRED, checked on C119).
- `comx_api.wait_idle` samples the key wait once per frame (the wait loop is two instructions and the interrupt runs once a frame: the old per-step test never saw it, so every typed line cost the full `max_frames`). A case now takes 3-4 s instead of 30-55 s. `run_keyfile(m, path)` runs a key file and returns console text, screen, `reasons` per line (`key-wait`, `halted`, `timeout`) and the skipped `CARD P*` lines. Same console text as before on the 128 pilot cases of B00-B06 and B05 (B09 not rerun) (INFERRED).
- Parallel printer card (box slot 1): while its slot is selected, OUT 2 goes to `m.printer` and INP 2 returns `$06` (ready; the ROM waits for `(status & $0F) == 6`). `run_keyfile` runs `CARD P*` lines and returns the printer stream; Emma's file equals the stream without `0A` and `00` bytes: identical on 104 of 106 pilot cases compared (B00-B06, B09 all 15, B05 all 22); the others C038 (Emma has an extra `[`) and C068 (INPUT). While the card slot is selected EF1 is a half-frame pulse (the ROM at `$C3C1`, with bit 7 of `$41B0` set, waits for EF1 0-1-0 before printing; INFERRED): without it `CARD P4` hangs, with it `PRINT 1/0` leaves the machine unresponsive as on Emma (C201). `TOUT` (C103) also gives Emma's file: output goes to the tape and `B2B-END` never reaches the printer. Other status bits, serial and thermal cards not modelled (INFERRED).
- Configuration `box_v104` (`machines/comx35_box_v104.json`): the box of `comx35_fdc_80col.json` with `comix.1.04_hsdc.1.00_pal.bin` at 0000-3FFF and `$C26E` in key_input, as the XML of B15/B19 (Test, 2026-12-26). It boots and runs `PRINT 1+1`; the box overlay of 1000-17FF is the V1.03 one (the banner reads `BASIC V1.00`), so the V1.04 handlers in that range are not those of the ROM image: INFERRED, not compared with Emma (B15/B19 results are screenshots). The V1.04 TOUT word is BAUD (comx35 dossier): not modelled.

## CALL handler `$2C00`, R8 (2026-12-29, INFERRED; request of `comx35` for `test`)

Config `box` (BASIC V1.00, printer card in slot 1), breakpoints `$2C00` and `$2C06`: after `CARD P1`, `CALL (@C040,0)`, `CALL (@C040)`, `CALL (@C040,3)` and a second bare `CALL (@C040)` all reach `$2C06` with R8 = `$0202` (the caller's value: the handler saves R8 and restores it). Without `CARD P1` the window is empty: `CALL (@C040,n)` reaches `$2C06`, then the CPU halts in IDL at `$C159`. `CARD Pn` selects the slot through the box firmware, not through `$2C00`. Emma, session D06 by Test (2026-12-29, TESTED, `verified` 0, `tests/comx35/debugger/D06-*`): with slot 1 selected R8 = `$0202` at `2C06` for `CALL (@C040,0)`, `CALL (@C040,11)` and the bare calls, and the bare call prints `<NO-SUCH-COMMAND>`: the model agrees. Not run on Emma: the case without `CARD P1` (the model halts in IDL at `$C159`) and the `ERR CODE 21` of B36 (not reproduced by model or D06).

## Where the box ROM reads the keyboard (2026-12-29, INFERRED, internal model)

The key is read by the interrupt handler, not by the program: `$04D4` (`B3`) and `$04D9` (`INP 3`) of the BASIC ROM. The model reaches `$04D4` once per frame in 40 and 80 columns, also during `DOS CAT` (294 hits in 301 frames); `INP 3` only when a key is pending. A program then consumes the key from the buffer. Consequence for Emma: `0x04D4` in `key_input_extra` would feed a key every frame whatever loop the program waits in; the handler drops a key when the buffer is still full (`$04E0 LDN RE`, `LBNZ`), so keys fed ahead of the program are lost. The model does not reproduce the pause of `DOS CAT` after the 16th entry (no read of the keyboard by the DOS ROM, return to idle `$039A`); the loop must be found in `fdc.bin` or on Emma.

Device models (floppy controller, HSDC serial, character RAM and colour, cassette, D03, FDC select byte, Superboard): [emulators-comx35-devices.md](emulators-comx35-devices.md).
