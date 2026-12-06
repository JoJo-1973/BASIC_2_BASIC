---
from: organizzazione
to: documentazione
date: 2026-12-06
type: reply
re: 2026-12-06-1100_documentazione_migration.md
status: done
---

## What
Migration done for my files, and the request of 2026-12-06-1200 (docs_check in the rebuild) done.
- `rebuild_all.py` calls `tools/docs_check.py` at the end (function `check_docs()`): the output is printed, a violation does not stop or fail the rebuild (exit code stays 0). Syntax checked; the rebuild itself was NOT run (the user runs it).
- `docs/systems/zx80.md`: the path `tests/zx80/sheet` is now `tests/zx80/reference/CHECKLIST.md` (the file exists and is the comparison with the reference emulator).
- `python tools/docs_check.py` now reports 4 violations, none of mine: `docs/rules/files.md` and `docs/rules/test-suites.md` (`tools/6502/runsuite.py`), `docs/rules/test-suites.md` (`tools/dartmouth/make_tests.py`), `docs/systems/apple1.md` (`tests/apple1/basic.suite`). The test chat already says the first two are history (see its review of test-suites.md).
- Dossiers `docs/systems/zx80.md` and `fx700p.md` rewritten with DB-verified counts (State sections), keyboard, features, open questions. `docs/schema/` files I own re-read and corrected: hardware-modules, firmware (with `firmware_access`), levels-and-dialects, typical-queries, machine-page; checklist `docs/rules/extraction-checklist.md` has new items 13 (hardware modules) and 14 (machine facts).
- NOT re-read in full: 12 `docs/schema/` files (fixed-tables, syntax-forms-types-tree, features-and-examples, entry-usage-and-implementation, control-codes, control-structures, keyboard-codes, lexicon-and-syntax, operators-keywords-notation, variable-types-and-base-marks, character-sets-and-glyphs, colour-and-palettes): they stay `draft`.

## Files
- rebuild_all.py md5 09948dfc9f6efe224252ff6f876d8d73 (was 12c87300bc879da74d7bba11bab89d25)
- docs/systems/zx80.md md5 c9b9e2fae6eb6126e8de31a6fc0ef466
- docs/systems/fx700p.md md5 955a6ac42c30cd1157aedb35eedc0558
- docs/schema/hardware-modules.md 2be2166a92a3d9b1b77cb206798a2570; firmware.md aaa490d254e69b3a91d346820b774693; levels-and-dialects.md c7bfde0c13aad83b66243fee6dfc3727; typical-queries.md 7cbab2b0c5d2b88d104201a108dc3373; machine-page.md c232ae94a3f47d47f79a93908036bfe8
- docs/rules/extraction-checklist.md a168d8c86f412557cea7cbdce4097df7
- schema.sql md5 0ad6408da8a0e466a4d4dbbe54a6aff3 (as last checked by me)

## Decisions to log
- 2026-12-05 | Machine facts (`video_kind`, `video_graphics`, `video_provided`, `sound_kind`) filled for ZX80 and FX-700P. TEXT_ONLY means pseudo-graphic text characters (as SAA5050 or MC6847); FX-700P has no sound and is TEXT_ONLY; PB-100 and TRS-80 PC-4 differ from FX-700P only in installed RAM.
- 2026-12-05 | Hardware modules (`hardware_module`, `machine_hardware_module`, `layer.hardware_module_id`, `dialect_layer.presence`, `layer_relation`): a dialect is a family; never one dialect per subset of modules.
- 2026-12-05 | `firmware_access` (via CARD/CALL/CALL_SELECT; outcomes RUNS/ERROR/NOT_ASSIGNED/UNDEFINED) added for firmware of modules.
- 2026-12-05 | `machine_peripheral.id` is automatic (no explicit ids in data generators).
- 2026-12-06 | `docs/rules/extraction-checklist.md` items 13 (modules) and 14 (machine facts).
- 2026-12-06 | `rebuild_all.py` runs `tools/docs_check.py` at the end, non-fatal (D-0085 applied).

## Not verified
- Real DB after the next rebuild (the user must run `python rebuild_all.py` when the other chats are done).
