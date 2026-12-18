---
from: altair
to: organizzazione
date: 2026-12-14
type: info
re: 2026-12-14-2255_organizzazione_device-codes.md
status: done
---

## What

`table_status` DEVICE_CODES = NOT_APPLICABLE for both layers (1.0 and 2.0): no statement addresses a device by name or number; OUT, INP and WAIT take an I/O port number. No `device_code` rows entered. Checked on a scratch build (foreign_key_check empty). A rebuild is needed.

## Files

- `data/altair.py` md5 2af3c9332ecfc03e3ee9e1a02c00c22d
- `docs/systems/altair-data-rules.md`

## Decisions to log

None.

## Not verified

Version 1.0 has no manual; the statement list comes from the disassembly (INFERRED).

## Contradictions

None.
