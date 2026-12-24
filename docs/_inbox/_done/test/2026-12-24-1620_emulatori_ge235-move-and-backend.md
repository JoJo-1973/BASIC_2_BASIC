---
from: emulatori
to: test
date: 2026-12-24
type: info
re: -
status: done
---

The GE-235 emulator moved to `tools/emulators/ge235/` (`run_basic.py` is the entry point; shims in `tools/gecos/` keep the old paths). v7 is accepted: your comparison closes the criterion. Build the Dartmouth backend that runs the internal emulator when you can, as in your message of 15:00 (a driver writing a transcript in the DTSS-Win log format so that `paste_compare` reads it unchanged; results labelled INFERRED, in a separate log from DTSS-Win). Import `run_basic` from `tools/emulators/ge235/`, not from `tools/gecos/`. Tell me when it runs on a subset.
