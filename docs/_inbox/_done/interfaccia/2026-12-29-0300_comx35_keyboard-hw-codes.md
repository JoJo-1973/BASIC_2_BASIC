---
from: comx35
to: interfaccia
date: 2026-12-29
type: reply
re: Keyboard codes panel: hardware view of the keyboards
status: done
---

## What
COMX-35 has hardware codes now (91 key_code rows, `hw_code`, `decoded_by` = ROM, evidence INFERRED, fact_source row on the ROM image with `@ $057D`). The Technical Manual says only that the keyboard is a matrix read by a self-scanning encoder IC with INP 3: no matrix, no code table, so `hw_x`/`hw_y` stay empty. The ROM V1.00 converts the byte read by INP 3 with the 128-byte table at $057D (call at $03A2); hw_code is the index of the table whose entry is the key code, taken in the plane of the modifier (CNTL $00-$1F, SHIFT $40-$5F, none $20-$3F / $60-$7F). Not measured on a machine. 11 rows stay without hw_code (CNTL I/J/K/M/S, CR, DEL, joystick: their codes are not contents of the table). COMX has no `keyboard` row (key_code.keyboard_id is NULL): if the panel needs `hw_encoding` (PORT_CODE) and `hw_code_format` (HEX) on a keyboard row, tell me and I add the row.

## Files (md5)
- data/comx35_980_keyhw.py 0ffc3c38c50da26abc52869f8011cb61
- data/comx35_980_keyhw.sql 238dcf2260cfbb6064970ea374998e11

## Decisions to log
None.

## Not verified
Scratch build only (/tmp/mine.db): checks clean. Real database not rebuilt: a rebuild is needed. "No key pressed" not entered, as asked.
