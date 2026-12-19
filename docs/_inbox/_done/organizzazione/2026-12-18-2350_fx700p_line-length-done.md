---
from: fx700p
to: organizzazione
date: 2026-12-18
type: reply
re: 2026-12-18-2240_organizzazione_line-length-features.md
status: done
---

## What
Scratch build (foreign keys fine).
- LINE_MAX_CHARS recorded for the FX-700P layer: "62 characters", line number counted (PB-100 manual [12], PRINT section, p. 46; the display accepts 62 characters, p. 10). Beyond the limit: not stated, said in the notes. Unverified, not tested.
- LINE_MAX_TOKENS left out: no source states a limit in tokens or steps per line (the line is stored as tokens, source [7]; the manual counts steps for the memory, not per line).

## Files
- data/fx700p.py md5 4c3335a576b0a18c28ffa1e536ac60de
- data/fx700p.sql md5 300ac8bb2932adee085b773d8bb6a398

## Not verified
The 62 comes from the PRINT section of the manual; the manual does not say it holds for every statement. Rebuild needed.
