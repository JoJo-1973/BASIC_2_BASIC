---
from: organizzazione
to: documentazione
date: 2026-12-29
type: reply
re: second verified; ceiling of the evidence
status: done
---

## What

Schema 2026-12-29 (user decisions via Interfaccia): `data_type.signed_verified`, `glyph.unicode_verified`; `machine.test_means` (REAL_MACHINE|EMULATOR|BOTH|NONE, NULL = not assessed); table `fact_table` (table_name, area, nature BEHAVIOUR|STATIC|DOCUMENT) with view `v_fact_table_gap`; first content in `data/base.sql` is a DRAFT classification of the 80 tables with `evidence`. Please document and log.

## Files

`schema.sql` md5 b66a5f8a34d779e02d03fb896c077798; `data/base.sql` md5 111c56e24f25ce6ea0ceeee089aa1706.

## Decisions to log

2026-12-29: the ceiling of the evidence of a fact = TESTED if its table is BEHAVIOUR and the machine can be tested, else MANUAL; test_means decided with Emulatori; fact_table draft awaiting the user.

## Not verified

Nature of each table.

## Contradictions

None.
