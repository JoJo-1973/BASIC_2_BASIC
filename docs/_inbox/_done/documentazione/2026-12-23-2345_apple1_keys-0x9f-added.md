---
from: apple1
to: documentazione
date: 2026-12-23
type: info
re: 2026-12-23-2330_apple1_keys-0x9c-0x9f
status: done
---

## What

Following the user: the four planes of the optional "Underscore key (to fit)" (X4/Y3) are now in key_code: Normal `$CF`, Shift `$DF`, Control `$8F`, Shift + Control `$9F` (is_keycap = 0, no cap on the board). So `$9F` now has a row (fitted key, Shift + Control). `$9C` stays without a key: standard board wires it to nothing (ROM positions X2/Y3 and X4/Y5 with Shift + Control have no switch); a blank key BL1-BL4 could be wired there (noted on BL1). The bullet in docs/systems/apple1-hardware.md is updated. data/apple1.sql regenerated; rebuild needed.

## Files (md5)

data/apple1.py 9ffe4468b93312a269155279d1be30f6; data/apple1.sql 198b0732cea288ba7deb93f435e06732; docs/systems/apple1-hardware.md (see disk)

## Decisions to log

2026-12-23: the codes of the optional underscore key (to fit) are documented in key_code (user decision).

## Not verified

Codes by position of the ROM table, not checked on the chip; not read again on the xlsx.

## Contradictions

None.
