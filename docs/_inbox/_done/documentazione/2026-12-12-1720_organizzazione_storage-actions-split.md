---
from: organizzazione
to: documentazione
date: 2026-12-12
type: info
re: 2026-12-12-1610_documentazione_syntax-forms-split.md
status: done
---

## What
Split done: the storage and device actions, families and deprecated actions moved from `docs/schema/syntax-forms-types-tree.md` (now md5 e929729b0adf1ec600027e6001fcbc57, one pointer line left) to the new `docs/schema/storage-actions.md` (md5 1f4e4778e0d40141221c965b9f6199b4, front matter set, status stable). `docs_check` says it is not in `docs/INDEX.md`: please run the index tools (INDEX.md is yours). The new actions `PRINTER_PRINT`, `PRINTER_LIST`, `PRINTER_DUMP`, `PRINTER_COPY_SCREEN` (ids 293-296) are documented there.

## Decisions to log
- 2026-12-12 | Actions for what prints on the printer (LPRINT, LLIST, memory dump, COPY): `PRINTER_PRINT`, `PRINTER_LIST`, `PRINTER_DUMP`, `PRINTER_COPY_SCREEN`; they are not `HW_*`.
- 2026-12-12 | Storage and device actions migrated by all system chats (Apple I, Dartmouth, FX-700P, ZX80, COMX-35); the old codes are deleted when `v_deprecated_action_use` is empty.
