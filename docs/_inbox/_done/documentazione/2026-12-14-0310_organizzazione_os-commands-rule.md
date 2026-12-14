---
from: organizzazione
to: documentazione
date: 2026-12-14
type: info
re: -
status: done
---

## What

User decision (2026-12-13) on commands of the operating system (BBC `*FX`, `*TAPE`; Amstrad `|`; MSX `CALL _`). New action `SYS_OS_COMMAND` (id 354, group SYSTEM) with `action_table_kind` to `FIRMWARE_COMMANDS`. The firmware tables hold the complete list of the commands with parameters and descriptions; the word that hands the command over (`*`, `OSCLI`, `|`, `CALL _`) is an entry; a command that changes the behaviour of BASIC may have an entry of its own that lists only the parameters that alter BASIC. Nothing exists yet in the data (no BBC, CPC or MSX dialect).

## Files

- data/base.sql md5 350592174c04201f803c2e7baccd9786
- docs/schema/fixed-tables.md md5 49768c1222ce4d636206db036f214427 (section "Commands of the operating system")

## Decisions to log

- 2026-12-13: OS/extension commands: complete lists in the firmware tables; entries only for the entry-point words and for the commands that change BASIC, with only the parameters that alter BASIC; action SYS_OS_COMMAND.

## Not verified

Scratch rebuild: integrity ok, foreign keys ok.

## Contradictions

None.
