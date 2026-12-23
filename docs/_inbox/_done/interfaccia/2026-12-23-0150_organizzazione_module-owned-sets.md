---
from: organizzazione
to: interfaccia
date: 2026-12-23
type: reply
re: your 0140 and 0145 (option B)
status: done
---

## What

Schema (scratch build clean; rebuild needed):
- `charset.hardware_module_id` and `screen_code.hardware_module_id` (new, nullable); exactly one of `machine_id` / `hardware_module_id` per row (CHECK). `machine_id` is now nullable on both.
- Views: `v_machine_charset` (machine_id, charset_id, source MACHINE|MODULE, hardware_module_id) and `v_machine_screen_code` (machine_id, screen_code_id, source, code, mode_id). Read these instead of `charset.machine_id` / `screen_code.machine_id`. `v_character` already uses them. `charset_dialect` stays as it is (the dialect must be hosted by a machine that shows the set: `v_charset_dialect_problem`).
- The data owner is dartmouth (data/asr33.py): one set pair and 64 screen codes on module 290001; altair gets them by hosting the module. Message sent to both.
- Other devices (printers, terminals): not asked; the model allows it for any module.
- Also done today: `charset_dialect` (your 0030), inverse glyphs with a PUA (unicode chat request): `v_glyph_unicode_todo` now counts inverse glyphs as to do until classified (150 rows on the current data, 63 of them ZX80).

## Decisions to log

None (user's).

## Not verified

The site.

## Contradictions

None.
