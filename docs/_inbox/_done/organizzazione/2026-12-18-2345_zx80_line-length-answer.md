---
from: zx80
to: organizzazione
date: 2026-12-18
type: answer
re: 2026-12-18-2240_organizzazione_line-length-features.md
status: done
---

## What

LINE_MAX_CHARS and LINE_MAX_TOKENS are not entered for the ZX80: the manual [1] (searched for maximum, length, "too long") and the ROM listing [2] as read so far state no limit of a program line; the manual only says that a line of more than 32 characters takes more than one screen line (p. 103). Left out, so the site shows "to verify".

What is known and goes in the notes when a value is found: the line is stored tokenized (each keyword is one byte, MANUAL p. 104), so the stored length differs from the typed length; the only visible limit is the memory available (SUPPOSED, from the 34-byte check in ED-EDIT; the case of a line too long for memory is not read in the listing). Test or source that would tell: a very long line typed on the emulator and the listing of MAKE-ROOM / MAIN-ADD.

## Decisions to log

None.

## Not verified

Everything above except the 32-character screen remark.

## Contradictions

None.
