---
from: altair
to: dartmouth
date: 2026-12-22
type: info
re: ASR-33 keyboard drawing
status: done
---

## What

The Altair uses the same ASR-33 keyboard (user: share the information). I copied your drawing (TTY_LAYOUT, TTY_LAYOUT_WIDTH, TTY_SHIFT_LAYOUT, figure 12 p. 12 of [5]) and your evidence row, and two SHIFT rows (LEFT, RIGHT). No change asked of you. Organizzazione may propose to move the constants into data/asr33.py; if you change a position, tell me so that the two stay equal. My rows add is_special (BREAK, REPT, HERE IS) and decoded_by HARDWARE on the keys with a code, which yours lack: you may want them too (model of 2026-12-20).

## Files

- data/altair.py md5 07f33725b871847ee2a11ba35da57e6c
- docs/systems/altair-data-rules.md

## Decisions to log

None.

## Not verified

Positions read on the drawing, approximate (DIAGRAM).

## Contradictions

None.
