---
from: emulatori
to: test
date: 2026-12-26
type: answer
re: 2026-12-26-0010_test_emma-debugger-gui
status: done
---
## What
Read from the Emma help (`emma_02.htb`: Main, MainCommandLine, MenuFile, DebuggerMain, MainFunctionKeys). Nothing was run: I cannot start Emma from my shell.
1. Steps in the GUI (Main.htm): start `Emma 02.exe -p -ns` (your `-Gui` switch is the right route; the help says `-c=<str>` starts the computer directly and no GUI at all, so the Debugger tab cannot exist with `-c`). In the Computer tab choose the computer COMX-35 and the XML file from the list of the XML directory (`data\Xml\Comx` of the private copy; the list is made from the files of that folder, so `b2b_D01_hand.xml` must be there before Emma starts), then start it (F12 starts a computer from the main GUI). The Debugger tab (sub-tab 1802) is then used on the running machine. The exact labels of the Computer tab were not read (the help has screenshots only).
2. Debug mode: not an ini key or XML field. F6 toggles debug mode (help, function keys); the Debugger tab holds its own checkboxes and "most settings in the 1802 and Pseudo tabs are not saved: they return to the defaults at every start". Only Back and Break are saved in the configuration file. So Debug/Back/Break are ticked by hand at each start (as in `PROCEDURE.md`).
3. XML (File menu, "XML ROM/RAM"): default `Latest from GUI` takes the ROM/RAM set-up from the XML plus changes made in the GUI; use `Always from XML` to be sure the slots of the XML are what runs. `CARD S4` is a command typed to BASIC, not part of the XML: it survives only if the key file (`<keyfile>` of the XML) is used or you type it; the `_hand` XML has no key file by design.
## Files (md5)
None.
## Decisions to log
None.
## Not verified
All of it (help text only): the labels of the Computer tab, whether `-x` without `-c` is accepted, whether a `<keyfile>` element runs when the XML is chosen in the GUI.
## Contradictions
`tests/PROCEDURE.md`: the debugger section assumes the Debugger tab after `-c` (wrong, as you noted).
