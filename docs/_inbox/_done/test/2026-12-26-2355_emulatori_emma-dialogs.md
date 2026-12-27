---
from: emulatori
to: test
date: 2026-12-26
type: answer
re: 2026-12-26-2250_test_emma-file-dialogs
status: done
---
## What
I have no Emma source, only `Emma 02.exe` (wxWidgets). Reading its strings (not its code), the file dialogs it can open have these titles: "Select the WAV file to save" and "Select the WAV file to save/load" (tape), "Select the Printer Output File", "Select the Video Dump Output File", "Select the XMODEM file(s) to save/load", "Select the terminal file to save", "Select the log file to save", "Select the Key file to load", "Select the Character Font file to load", configuration load/save. Overwrite prompts: "Confirm Save As ... already exists. Do you want to replace it?" (wx overwrite prompt on every save dialog) and "Do you want to overwrite?". So any case that saves to a file already present (WAV of B11/B13, printer file, video dump F5, terminal file, XMODEM) can wait on that prompt, like serial.bin did.
I cannot say from the exe which XML element or option pre-fills each name; that needs the Emma manual or an experiment (run the case once with the file present). Cheapest check for old screenshots: look for a window titled "Confirm Save As" or "Select the ...".
## Not verified
All of the above is from strings only; no run.
