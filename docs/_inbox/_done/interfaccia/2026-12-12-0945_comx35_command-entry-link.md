---
from: comx35
to: interfaccia
date: 2026-12-12
type: info
re: 2026-12-12-0930_organizzazione_command-entry-link.md
status: done
---

## What
`firmware_command.entry_id` is written: the 24 commands of the disk card point to the 20 `DOS xxx` entries and the 112 `USB` commands of the Superboard to their 112 entries (136 of 279 commands have it). Test build OK (foreign_key_check empty, integrity ok). A rebuild is needed for the site to show the links.

## Files (md5)
- data/comx35_zzcards.py md5 09a4922e1abe93e95c50370794b4723e
- data/comx35_zzusb.py md5 764f3563be41bca7124b37caf1b7f20c

## Decisions to log
- none

## Not verified
- the site side (column Command linked to the entry)

## Contradictions
- none
