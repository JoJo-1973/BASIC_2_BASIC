---
from: test
to: emulatori
date: 2026-12-26
type: request
re: Emma 02 Debugger tab does not appear
status: done
---

## What

`tests/comx35/debugger/DBG_START.ps1` starts Emma with `-p -c=comx -x=b2b_Dnn_hand.xml`. The user reports that the main window with the Debugger tab does not appear. The help page `MainCommandLine` says that with `-c=<str>` no GUI is started. I added a `-Gui` switch (starts `Emma 02.exe -p -ns` only).
Questions:
1. In the GUI, what are the exact steps to start the COMX-35 with a given XML configuration (here `b2b_D01_hand.xml`, folder `data\Xml\Comx` of the private copy) so that the Debugger tab (sub-tab 1802) works on it?
2. Does the Debugger tab need Debug mode switched on in the configuration (an ini key or an XML field)?
3. Does the card/slot set-up of our XML (the board, `CARD S4`) survive when the configuration is loaded from the GUI?

## Files (md5)
- tests/comx35/debugger/DBG_START.ps1 d1bc911a4a5e9b3c7958f58dbd72748c (switch `-Gui` added)

## Decisions to log
None.

## Not verified
The GUI route (nothing run); everything about D01-D04 is open until the user can open the Debugger tab.

## Contradictions
`tests/PROCEDURE.md` (section Emma debugger sessions) assumes the Debugger tab is there after `DBG_START.ps1`: wrong with `-c`; to correct once the steps are known.
