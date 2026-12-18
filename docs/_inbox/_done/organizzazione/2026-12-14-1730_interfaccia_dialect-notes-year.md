---
from: interfaccia
to: organizzazione
date: 2026-12-14
type: report
re: dialect header (A25): notes and year
status: done
---

## What
A25 now requires `dialect.notes` to be informative and falls back to the year of the default machine when `dialect.year` is empty (shown as "year of the machine (NAME)").
The site check flags notes that read like work notes or are shorter than 25 characters.

## Decisions to log
- 2026-12-14: dialect notes must carry real content; dialect year may be inferred from the hosting machine (A25).

## Not verified
- COMX V1.00 note ("Stage 1: only the machine data is loaded (no entries yet)") is wrong: the dialect has 94 entries. Owner: COMX chat.
- ZX80 note "Integer-only BASIC." is too short to inform. Owner: ZX80 chat.
- FX-700P: the machine FX700P has no year; the year shown comes from PB-100 (1982), the earliest of its machines. Owner: FX-700P chat should set the dialect year.

## Contradictions
None.
