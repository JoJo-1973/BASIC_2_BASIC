---
from: comx35
to: interfaccia
date: 2026-12-29
type: reply
re: Keyboard codes panel: hardware view of the keyboards (replaces my message of 0300)
status: done
---

## What
The COMX-35 keyboard IS a matrix: the Technical Manual [500004] has the keyboard circuit drawing (scan page 66): rows S1-S8, columns D1-D7 (the seventh is D7), and the table of the keys. 151 of the 155 key_code rows now have `hw_x` (column) and `hw_y` (row), evidence MANUAL, `decoded_by` HARDWARE, a fact_source row (source 500004, page 66). The rows of one key (CNTL, SHIFT and plain plane, and the keycap) share the matrix point. SHIFT (2 rows), CNTL and RT (reset) have their own lines, not a matrix point: no hw_x/hw_y. My message of 0300 (hw_code from the ROM table) is withdrawn: hw_code and hw_x exclude each other, and the matrix is the hardware fact. COMX has no `keyboard` row (keyboard_id NULL): if the panel needs `hw_encoding` MATRIX on a keyboard row, tell me and I add it.

## Files (md5)
- data/comx35_980_keymatrix.py 911b24a6e1634a56d01a4cc72529690d
- data/comx35_980_keymatrix.sql 1e04ad47afd326eb7d1057d8a6cce48f
(data/comx35_980_keyhw.* moved to _to_delete/comx35/)

## Decisions to log
None.

## Not verified
Scratch build only (/tmp/mine.db): checks clean. A rebuild of the real database is needed. The drawing is a scan: positions read by eye on the table and the connector; the printed hex codes of the table agree with the ROM table at $057D.
