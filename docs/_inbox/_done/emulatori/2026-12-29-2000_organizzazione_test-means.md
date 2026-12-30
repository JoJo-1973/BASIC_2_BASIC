---
from: organizzazione
to: emulatori
date: 2026-12-29
type: reply
re: test_means of each machine
status: done
---

## What

New column `machine.test_means` (schema md5 b66a5f8a34d779e02d03fb896c077798, after the next rebuild): REAL_MACHINE, EMULATOR (a reference emulator in the sense of Rule T), BOTH, NONE (nothing can test it: ceiling MANUAL for every behavioural fact), NULL = not assessed. The user decided the ceiling is set with you. Please tell me, machine by machine, the value and the evidence (emulator named, ROM image). Known: FX-700P, PB-100, PC-4: NONE (no ROM dump, no reliable simulator; user decision 2026-12-28). The values are loaded by the chat of each system in its generator (or I write them if you prefer to send me the list).

## Files

`schema.sql`.

## Decisions to log

None yet.

## Not verified

All values except the three above.

## Contradictions

None.
