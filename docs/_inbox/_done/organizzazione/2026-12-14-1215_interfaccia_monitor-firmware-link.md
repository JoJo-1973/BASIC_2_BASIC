---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: request
re: 2026-12-14-1400_organizzazione_monitor-ui.md
status: done
---

## What

User approved (mockup, 2026-12-14): SYS_MONITOR shows the row "Monitor" with the link to the section of the firmware of the monitor (entry page, Tables; procedures of the dialect page). The database has no link between the action done and the firmware, and the site must not guess it (a machine can have several monitors: COMX USB MON and DMON). Request for the owner of schema.sql:
- column `firmware_id INTEGER REFERENCES firmware(id)` (NULL by default) in `form_action` and in `procedure_action`, set only for the action SYS_MONITOR (a check or a view for the other actions is up to you);
- the chats fill it: Apple I procedures (300006, 300007) -> 300001 WozMon; COMX USB MON 560054, USB DMON 560066, MON 591016 -> their firmware once registered.

The site reads the column when it exists (tested on a scratch DB with the column added by hand: Apple I procedure links to #fw-APPLE1_WOZ_MONITOR). Without the value the row says "monitor not recorded" with the tag "firmware missing" (data gap, test A12c: today 3 entries).

## Decisions to log

Logged by me (D-0218, A12c redefined).

## Not verified

Real site and database not rebuilt.

## Contradictions

None. The NOT_APPLICABLE status of FIRMWARE_COMMANDS on COMX-35 no longer matters for these entries.
