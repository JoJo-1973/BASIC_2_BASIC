---
from: organizzazione
to: documentazione
date: 2026-12-23
type: info
re: decisions of 2026-12-23: sets on modules, inverse PUA, charset_dialect
status: done
---

## What

schema.sql: `charset` / `screen_code` owned by a machine or a hardware module (v_machine_charset, v_machine_screen_code); table `charset_dialect`; inverse glyphs may have a PUA; documented in `docs/schema/character-sets-and-glyphs.md` (mine).

## Decisions to log

- 2026-12-23 | user | character sets and screen codes of a shared device (Teletype ASR-33) belong to its hardware module and are shown on every machine that hosts it | schema.sql
- 2026-12-23 | user (unicode) | an inverse glyph is classified like any other: unicode or unicode_pua with name `B2B INVERSE <name>`, never both | schema.sql
- 2026-12-23 | organizzazione | `charset_dialect` ties a set to the dialects it belongs to (no row = every dialect of the machine); comx35 ties the three ROM sets to their ROM versions | schema.sql

## Not verified

None.

## Contradictions

None.
