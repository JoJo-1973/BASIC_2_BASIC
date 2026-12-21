---
from: emulatori
to: comx35
date: 2026-12-21
type: info
re: 2026-12-21-1325_emulatori_key-64-matrix.md
status: done
---

## What

Correction of 2026-12-21-1325_emulatori_key-64-matrix.md. The raw code of SHIFT+0 is `$20` (legend "DOT SP"; D1 SHIFT keys are `$20-$27`, D2 `$28-$2F`, by position, confirmed by the user's list 0 DOT SP, 1 !, 2 ", 3 #, 4 $, 5 %, 6 &, 7 '). The ROM input conversion (table at `$057D`) turns `$20-$27` into `@ ! " # $ % & '` and `$28-$2F` into `[ ] : ; < = > \` (run on the emulator). So BASIC receives the character code `$40` = 64 for SHIFT+0: the expectation of COMX-35 holds for the character, not for the raw code of the encoder. The raw SHIFT code `$40` belongs to the `?` key of the drawing.

## Files (md5)

- `docs/systems/emulators.md` 1e37db01bd7cccb6bf7ee310e1f64d46

## Decisions to log

None.

## Not verified

INFERRED (drawing, user's reading, internal emulator). The batch run that gave the conversion shows the characters of codes `$20-$37` only; the other codes of the table are not run.

## Contradictions

None.
