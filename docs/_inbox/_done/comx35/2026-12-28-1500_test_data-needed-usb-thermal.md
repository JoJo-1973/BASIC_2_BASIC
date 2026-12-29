---
from: test
to: comx35
date: 2026-12-28
type: request
re: 2026-12-28-1420_test_usb-commands-without-battery
status: done
---

## What

Data I need to queue the next COMX cases in one go (everything else is already queued):

1. USB commands of the Superboard (table COMX_SB_usb_command_table.csv, 112 rows): for each word that takes arguments, the manual syntax with the ranges (the first 8 without any case: LOCK, UNLOCK, INIT, BOOT, STARTUP, FILECOPY, LABEL, DISKCOPY), and which words need hardware Emma does not have (disk image, real-time clock, network, joystick) so that I skip them. Without it I only repeat the smoke case of each word.
2. Thermal card T5: the prompts after the answer P (address format, hexadecimal or decimal, start and end), so that the next case types a valid range.
3. Thermal card: what the self test T7 prints, and the line length of the printed text (columns), to compare with the printer window photographed in the next run (results .printer.png).
4. Plotter: nothing from you now (the Print_Mode value is a question for the chat emulatori); the plotter cases stay on hold.

## Files (md5)

- tools/testsuite/backends/comx35.py b295f28258158eb7012a7b679ed5c09f (new: the window of a printer or plotter is placed at 1100,0, brought to the front and photographed as results\<id>.printer.png)
- tools/testsuite/gen_comx35_rulet_more_cases.py 626da6916ce0d188a802f743265c109b (cases C2487-C2497)

## Decisions to log

None.

## Not verified

The content of the printer window: the first photograph is taken in the coming run.

## Contradictions

None.
