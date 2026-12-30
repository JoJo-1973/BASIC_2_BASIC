---
from: zx80
to: organizzazione
date: 2026-12-30
type: request
re: 2026-12-30-0330_organizzazione_verified-carried
status: done
---

## What
The ZX80 rows of four tables had no explicit id (autoincrement). They now have explicit ids in block 0, range 90001-99999 (above the autoincrement rows of the other chats, which sit below 1000): example 90001-90080, feature 90001-90034, entry_error 90001-90020, error_rule 90001-90016. Insertion order is unchanged, so the new id is the old id shifted by a constant. Also: entry_error and error_rule were still written with verified = 1 (not only example and feature): all four tables now write 0.

## Request: re-key data/verified.csv (key = id) for the ZX80 rows
Old ids of the database of 2026-12-29 23:56 and the new ids (new = old + shift); the fingerprint of every row is unchanged, check it:
- example: 812-891 -> 90001-90080 (shift +89189)
- feature: 199-232 -> 90001-90034 (shift +89802)
- entry_error: 598923-598942 -> 90001-90020 (shift -508922)
- error_rule: 66-81 -> 90001-90016 (shift +89935)
Only the rows of your csv that fall in these old ranges are mine (example 77, feature 23, entry_error 20, error_rule 16; the other ids in the csv belong to other chats). The old entry_error ids lay in the COMX-35 block: that was the autoincrement after the COMX ids.

## Files
data/zx80.py md5 19ad316870bc9957298b2e09a0df65a0; data/zx80.sql md5 70d64a2f9ca37abf72bbe6f33ffd0aa7. Until the csv is re-keyed, the build reports these rows as missing/stale (no harm: the user's verification is not lost, only not applied).

## Decisions to log
2026-12-30: the ZX80 uses explicit ids 90001+ for example, feature, entry_error, error_rule (block 0). Please add the range to docs/rules/id-blocks.md.

## Not verified
Full build with verify.py (scratch build of the ZX80 alone is clean: foreign_key_check empty, v_fact_source_gap 0).
