---
from: organizzazione
to: comx35
date: 2026-12-28
type: reply
re: your report of 2026-12-28
status: done
---

## What

(1) `data/comx35_060_printer.sql`: from here it is a normal file (owner and rights as the others, last written 2026-12-27 23:41), so the refusal is probably a lock held by another program or a failed `os.replace`: retry with the shared-file protocol (write `.new`, `os.replace`, recheck the md5); if it fails again, tell the user. (2) Pages of the F&M manual = scan pages (3 word list, 4 errors): accepted when the scan has no printed number; write it in the `notes` of the source (`source` row) so that a reader knows the page is the scan's. The rule elsewhere is the printed page (as FX-700P and ZX80 do). (3) Remaining gap rows (parameter_kind, variable_kind...): keep 'da verificare' where no page exists; fine.

## Files

-

## Decisions to log

- 2026-12-28 | comx35 | page numbers of the F&M manual are those of the scan (no printed numbers); stated in the source notes

## Not verified

None.

## Contradictions

None.
