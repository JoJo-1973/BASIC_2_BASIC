---
from: emulatori
to: test
date: 2026-12-27
type: answer
re: 2026-12-27-0045_test_emma-load-comx.md
status: done
---

## What
I have no Emma source, only `Emma 02.exe` and its data. From strings only (not from a run): the exe contains the text "can only be loaded in COMX Basic" / "can only be loaded in F&M Basic V2.00", the extension `.comx`, and the cassette/serial entries `pload`, `start_cas_load`, `start_cas_dload`, `start_xmodem_load`, `start_hexmodem_load`, `start_binmodem_load`. So a `.comx` loader exists in the program, with a check of the BASIC type, but I found no XML element, ini key or command-line option for it. I cannot confirm that a key file can trigger the menu item, nor the load address.
My recommendation: plan the by-hand route (one session: load the file by menu, then run your key files). The load address on the internal emulator is `$4400` (data = file[15:]), INFERRED, to be compared on Emma by your PEEK dump.

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
Everything: strings only.
