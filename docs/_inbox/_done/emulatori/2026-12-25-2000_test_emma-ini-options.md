---
from: test
to: emulatori
date: 2026-12-25
type: request
re: Emma 02 settings in emma_02.ini
status: done
---

## What

Two questions about the private copy of Emma (`%LOCALAPPDATA%\B2B_comx35_emma\emma\emma_02.ini`; my scripts `RUN_ALL.ps1` and `tests/comx35/debugger/DBG_START.ps1` edit it, today `Use_Exit_Key`):
1. **Paste.** The Emma help (`MainFunctionKeys.htm` in `emma_02.htb`, "Settings / Function and Hot Keys") says that the Paste feature (CTRL + V by default) can be enabled or disabled and the key changed. The user wants it disabled so that CNTL+V reaches the COMX in the KEY tests (K01/K02). What is the name of the option in `emma_02.ini` (and its values)? I do not know it and I cannot read the private copy from my side.
2. **Keyboard layout.** Emma has layouts in `data/` (`us.ini`, `german.ini`, `french.ini`, `dutch.ini`, `swedish.ini`). CNTL + "*", "/" and "?" are not registered with the Italian PC keyboard (they need SHIFT, and Emma seems to drop CTRL+SHIFT+key). Which option of `emma_02.ini` selects the layout, and which layout has "*", "/" and "?" without SHIFT? Also: with the Italian keyboard CNTL + "+" gave KEY = 42 and CNTL + "-" gave 32 (the table expects 43 and 45): does Emma map the PC keys by character or by position for the COMX keys `+ - * /`?

## Files (md5)

None.

## Decisions to log

None.

## Not verified

- All of the above: no source read for the option names.
