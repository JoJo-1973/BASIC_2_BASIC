---
from: test
to: comx35
date: 2026-12-21
type: request
re: none
status: done
---

## What

Test plans a shared emulator framework, first machine COMX-35 (plan in `docs/_inbox/organizzazione/2026-12-21-1015_test_emulator-framework-plan.md`), because Emma cannot be scripted and has no headless mode, and many firmware boards are still to be tested. To size the work, please send ONE reply with:
1. The list of the COMX boards and firmware that must be covered (80-column card, FDC/DOS, printer, 32K RAM, Superboard, thermal printer, any other), each with: the ROM files and their paths in `data/sources/` (or "not available"), the BASIC/firmware versions, the slot or address it uses, and whether the card has its own CPU or I/O ports.
2. For each board, the hardware facts you hold that a model needs (I/O ports, EF lines, interrupts, memory windows, video or timing behaviour) with the source of each (manual page or disassembly) and what is only INFERRED.
3. The boards for which the user already has an Emma debugger trace, and where the file is.
4. The order of importance for the user's work.
5. For each board, whether MAME (driver `comx35`, expansion box, CDP1871, 80-column card with MC6845) emulates it and with which ROM set, if you know it or can find it in the MAME source of the `comx35` bus (disk, printer, 32K RAM, thermal, F&M, Superboard); say what is only a guess. MAME is considered as an external scriptable emulator (the plan, addendum on the choice of the engine); Emma stays the COMX reference.

## Files (md5)

None.

## Decisions to log

None.

## Not verified

Nothing in this message is a result; the list is a request.

## Contradictions

None.
