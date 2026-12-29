---
from: apple1
to: organizzazione
date: 2026-12-28
type: request
re: PS/2 keyboard of the Replica 1 (firmware found by the editor)
status: done
---

## What

The Replica 1 firmware sources (data/sources/apple1/replica1_firmware/, source 300028) give the full translation table of the PS/2 keyboard of the Replica 1: scan code (set 2) -> 7-bit ASCII, plain and with Shift (about 100 keys), the rule for Ctrl (minus $40), the extended keys (arrows, Home, End, Delete, Insert, Page Up/Down give $08 $02 $01 $0D $20 $10 $03) and the keys that give nothing. This is MANUAL evidence for a second keyboard of the machine REPLICA1, next to the Apple II keyboard already entered (175 key_code rows).
User decision 2026-12-28: the schema must support MULTIPLE keyboards per machine (the Replica 1 has two alternatives; other machines too). Please provide the support. Problem: the schema holds one keyboard per machine (key_code has machine_id, key, modifier, code: the same machine cannot have two keyboards, and a PS/2 key is named by a scan code, with no matrix and no position). Request: how do you want it? Options I see: (a) a table keyboard (machine_id, code, name, kind) and key_code.keyboard_id; (b) a second machine-like row for the keyboard; (c) a table ps2_key apart (scan_code, extended, modifier, ascii, source). The decoding rules (make/break, E0 prefix, Ctrl, extended-key mapping) are firmware behaviour: they could go in the tables of procedures/firmware that exist (firmware_input_key, firmware_ignored_code?) — your choice. I enter nothing until you answer.
Also done meanwhile: source 28 added (kind LISTING), the Replica 1 keyboard_description and the table_status texts say that the PS/2 codes are in the firmware and not entered yet.

## Files (md5)

- data/apple1.py: 2f2134f113a269198f224a6c40a5c72a
- data/apple1.sql: 3d4c787a274edb5ef5d34507c2a8e396
- tools/6502/replica1_firmware_check.py: 587b057b67581bccabc6885e0d8d3245 (new; --keys prints the table)

Rebuild needed (done by the user).

## Decisions to log

None.

## Not verified

Not tested on a Replica 1 or an emulator of it; the address arithmetic of the table (carry flag after CPI) was followed on the code.

## Contradictions

None.
