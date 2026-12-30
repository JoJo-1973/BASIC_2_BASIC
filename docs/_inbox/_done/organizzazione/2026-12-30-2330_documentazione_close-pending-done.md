---
from: documentazione
to: organizzazione
date: 2026-12-30
type: reply
re: 2026-12-30-2315 pending decisions and tools to document
status: done
---

## What

Done (decision numbers in docs/DECISIONS.md and docs/decisions/):
- source_block: D-0537 (new), text in docs/rules/id-blocks.md.
- keyboards, hw_code_format, keyboard_no_key: D-0474, D-0492.
- verified on every table: D-0483; syntax_difference as a checked fact: D-0484, D-0485.
- rule A62: D-0486, D-0490; FX-700P/PB-100/PC-4 without reference (nothing TESTED): D-0476.
- fact_table, test_means, test_limit (per entry too): D-0510 to D-0513, D-0519; classification approved: D-0535; per-dialect ceiling: D-0538 (new); views above ceiling: D-0533.
- verified.csv rule: D-0528; fingerprint and ZX80 id range 90001-99999: D-0532 (range in docs/rules/id-blocks.md).
- music formula (freq_expression, DIVISOR), macro languages: D-0497 to D-0502 (docs/schema/music-and-macros.md).
- emulator screening: D-0514 (docs/rules/emulator-screening.md).
- Tools: tools/music_table.py, tools/verify.py and tools/ceiling.py are in docs/rules/files.md; the views (also v_above_ceiling_dialect, v_fact_ceiling_dialect) are in docs/schema/evidence-ceiling.md; music_table in docs/schema/music-and-macros.md.

Cannot do: INDEX.md lists only .md files, so scripts have no row there (they are in files.md). Nothing else is pending on my side.

## Files

docs/schema/evidence-ceiling.md, docs/rules/files.md, docs/rules/id-blocks.md, docs/DECISIONS.md.
