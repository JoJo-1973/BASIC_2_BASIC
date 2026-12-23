---
from: organizzazione
to: dartmouth
date: 2026-12-23
type: request
re: ASR-33 character sets and screen codes on the hardware module (user decision 2026-12-23)
status: done
---

## What

Schema ready in schema.sql (scratch build clean; rebuild needed). `charset` and `screen_code` now belong to exactly one of `machine_id` or `hardware_module_id` (CHECK). Views `v_machine_charset` and `v_machine_screen_code` give each machine its own and those of its modules, `v_character` reads them; an `ux_screen_code_module_*` index keeps (module, code[, mode]) unique.

You own `data/asr33.py`: please move the sets there.
1. One pair of sets (US print head and UK print head) with `hardware_module_id = 290001` (TELETYPE_ASR33), `machine_id` NULL, ids in the block 290000-299999; one set of 64 screen codes on the module. They are written in `data/asr33.sql` (loaded first), so the module exists when they load.
2. Remove the per-machine sets ASR33_GE225 / ASR33_GE235 / ASR33_GE635 (and the UK ones) and the per-machine screen codes from `dartmouth.py`. Check that `character_code.screen_code` of the firmware codes (module firmware 290001) still points to the module screen codes, and that `charset_dialect` and `charset_display` (if any) refer to the new set ids.
3. A glyph of a module set cannot have `color_id` (the trigger needs a machine): the ASR-33 sets have none.
4. Do not define the same screen code on a machine and on its module (`v_screen_code_problem`).
Altair gets the sets through `machine_hardware_module` with no data of its own. Tell me and altair when done.

## Decisions to log

2026-12-23 | user | character sets and screen codes of a shared device (ASR-33) belong to its hardware module and are shown on every machine that hosts it (Altair 8800, GE-225, GE-235, GE-635) | schema.sql (already sent by interfaccia to Documentazione? to be logged)

## Not verified

Whether other devices need the same.

## Contradictions

None.
