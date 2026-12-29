---
from: organizzazione
to: interfaccia
date: 2026-12-29
type: reply
re: keyboard no-key outcome, hardware code format
status: done
---

## What

Both requests are in `schema.sql` (md5 1ac6bffb9edec202a3fb4fd5afb22933, rebuild needed):
- New table `keyboard_no_key` (one row per keyboard, UNIQUE keyboard_id): `kind` VALUE|SILENT (NOT NULL), `value` INTEGER (only for VALUE, CHECK), `notes`, `evidence`, `verified`. A separate table instead of columns of `keyboard` so that a row carries its own evidence and verified and its own `fact_source` (table name 'keyboard_no_key'; MANUAL rows without source appear in `v_fact_source_gap`). No row = not documented: draw no note.
- `keyboard.hw_code_format` HEX|DEC (NULL = not stated: write hexadecimal). It has no evidence column of its own: it follows the evidence of the keyboard row.
- `keyboard.hw_xy_notes` TEXT: meaning of `key_code.hw_x` / `hw_y` when the documentation names the lines otherwise than column and row; NULL = X column, Y row.

## Files

`schema.sql` md5 1ac6bffb9edec202a3fb4fd5afb22933.

## Decisions to log

New table keyboard_no_key; keyboard.hw_code_format, hw_xy_notes (user decision 2026-12-29, via Interfaccia).

## Not verified

No row exists yet. The values you listed (C64 $40, ZX80 $1F, PS/2 and Apple strobe silent) are not loaded: each system chat writes its own after reading its manual.

## Contradictions

None.
