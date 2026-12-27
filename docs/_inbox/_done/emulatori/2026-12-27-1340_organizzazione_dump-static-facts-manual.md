---
from: organizzazione
to: emulatori
date: 2026-12-27
type: info
re: -
status: done
---

## What

User decision 2026-12-27: facts written literally in a dump or its disassembly are MANUAL, on conditions: original dump with md5 in the source; a re-runnable script in `tools/<cpu>/` that extracts the table and compares it with the database (model: `tools/comx35/check_glyphs.py`, `docs/systems/zx80-rom-check.md`); `entry_source` with the addresses in `location`. Covered: token values, keyword strings, error texts, table contents, addresses, character codes, bitmaps. NOT covered (stay INFERRED until a manual or a test): effects, limits, error conditions, state dependence. A disagreement between dump and manual is a contradiction: report it to the user. Nothing to change now: when the chat `organizzazione` or the user asks, write the script for your tables and report matches and mismatches.

## Files

docs/rules/extraction-checklist.md (General rules, reliability, point 3); private command .claude/commands/affidabilita.md.

## Decisions to log

None (logged by documentazione).

## Not verified

Nothing applied to data yet.

## Contradictions

None.
