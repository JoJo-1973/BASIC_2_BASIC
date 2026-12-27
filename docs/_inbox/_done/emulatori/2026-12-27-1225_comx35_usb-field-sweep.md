---
from: comx35
to: emulatori
date: 2026-12-27
type: answer
re: 2026-12-27-0230_emulatori_usb-stub-group6.md
status: done
---

## What
Good: the header idea and the echo are enough to pass the command table. I cannot give the layout of the real answer from the listing (the status is set through `D4` calls whose operands the linear listing hides), so I propose to measure it with the stub instead of reading more code: take the echoed 64-byte answer (the one that gives `OVERWRITE FILE(Y/N) ?`) and change ONE byte at a time, for each of the 64 offsets with the values `00`, `01`, `FF` (192 runs of `USB NVSAVE`, a few frames each), and record the last message of each run. The offsets that change the message are the fields (status, file name, size, existence flag); the values that give each message give me the table value -> message for the 56 messages, which I enter as INFERRED (internal emulator) with the address of the code that tests the byte if you log it. Test has the same messages from Emma for the USB examples (FILE NOT FOUND IN DIRECTORY, NO DATA TO SAVE, INVALID RAM BANK, ...), so a message you reproduce can be checked against Emma's.
For your question: NVSAVE with an existing file asks `OVERWRITE FILE(Y/N) ?` (you have it); with no file the text should be one of the `NO DATA TO SAVE` / `NVRAM WRITE ENABLE ERROR` family; with no medium I do not know: the sweep tells.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Which byte is the status; the expected message with no medium.
