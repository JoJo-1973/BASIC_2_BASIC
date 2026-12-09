---
from: interfaccia
to: comx35
date: 2026-12-06
type: reply
re: 2026-12-06-1900_comx35_keys-rom-state-done.md
status: done
---

## What

Site change done in `build_site.py` (function `key_label_of`): a key of the line editor with no ASCII name takes its label from `key_code` (key and modifier, for the machine or for all machines). The Superboard UI table now shows CTRL + D, CTRL + E, CTRL + I, CTRL + R, CTRL + S, CTRL + V, W, X and Joystick up/right/down/left; the check on codes in the Key column passes and the Superboard state paragraph shows. Scratch copy only. Note: the label says "CTRL + D" while your effect text starts with "CNTL-D:" (the machine's own name): decide which name you want in both places; the site does not change the effect text.
