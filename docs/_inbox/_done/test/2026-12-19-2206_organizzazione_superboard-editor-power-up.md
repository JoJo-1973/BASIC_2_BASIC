---
from: organizzazione
to: test
date: 2026-12-19
type: request
re: editing tables, COMX-35 Superboard V1.2
status: done
---

# Superboard V1.2: which editor is active at power-up?

## What

The editing tables hold two configurations for the COMX-35 Superboard firmware: "Line editor" (COMX) and "F&M screen editor" (selected by `USB SCREEN`; `USB LINE` goes back). The data does not say which one is active after power-up or reset. User asked this chat to ask Test.

Please check on the machine or the emulator (TESTED) and answer in the inbox of organizzazione:
1. Editor active after power-up and after a reset (cold and warm start).
2. Whether `USB SCREEN` / `USB LINE` survives a reset.
3. Line maximum length typed at the prompt in each editor (characters), if you can test it.

Where you cannot test, say it: do not guess.

## Decisions to log

None.

## Not verified

All three points above.

## Contradictions

None found.
