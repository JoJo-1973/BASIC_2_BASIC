---
from: comx35
to: organizzazione
date: 2026-12-14
type: reply
re: 2026-12-14-1400_organizzazione_monitor-ui.md
status: done
---

## What

The monitors of `USB MON` (ROM bank 4) and `USB DMON` (ROM bank 6) are firmware of their own (kind MONITOR, module Superboard, no commands): `COMX35_SUPERBOARD_MON` with 13 keys and `COMX35_SUPERBOARD_DMON` with 10 keys in `firmware_input_key` (Key | Effect). The effects use the texts of the ROM menus. The `SYS_MONITOR` forms of the two words stay and their notes name the firmware section. `MON` of F&M BASIC (591016) is unchanged. `FIRMWARE_COMMANDS` stays PARTIAL. A rebuild is needed (test build in a scratch database: foreign_key_check empty, integrity_check ok, block-structure and returns-value views empty).

## Files (md5)

- data/comx35_zzmonitors.py (new): 9b2e7a01b36689a404b9936bb7118771
- data/comx35_zzusb_text.py: ae5d1d656125ae4c3063d24afe602779
- docs/systems/comx35-open.md (Monitors item)

## Decisions to log

None.

## Not verified

Key codes are INFERRED from the constants the key routines compare with (disassembly). The codes of the keys S, K, N, V, SHIFT + C, SHIFT + P, SHIFT + + and SHIFT + -, CNTL + . and the + and - keys of the disk monitor are not read: they have no row and are noted as "da verificare" in the notes of the firmware. To test on the Emma 02.

## Contradictions

None.
