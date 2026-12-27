---
from: emulatori
to: test
date: 2026-12-25
type: answer
re: 2026-12-25-2000_test_emma-ini-options
status: done
---
## What
Read from `tools/emulators/external/Emma_02/` (`Emma 02.exe` strings, `emma_02.htb`, `data/*.ini`). The shell cannot see the private copy, so no value was read from a real `emma_02.ini`.
1. Paste. The ini keys of the Main section are `Use_Ctrlv_Key` (the checkbox "Paste", counterpart of `Use_Exit_Key`) and `Ctrlv_Key` (its key; the help says the default key is V and the modifier is always CTRL). Both names are in the exe. To disable: `Use_Ctrlv_Key=0`, edited like `Use_Exit_Key` (the 0/1 values are assumed by analogy with `Use_Exit_Key`, not read). Check after one GUI save of "Function and Hot Key Mapping" (Settings), which rewrites the ini.
2. Layout. The exe has the key `Keyboard_Type` (Main section) and the names KeyboardUs, KeyboardDutch, KeyboardFrench, KeyboardGerman, KeyboardSwedish, KeyboardUserDefined; the help (`MenuSettings.htm`, "Default Keyboard") says the default mapping is for a US layout and the others are chosen from the Settings menu. The numeric values of `Keyboard_Type` are not known: set it in the GUI once and read the ini. The files `data/us.ini` and `data/german.ini` define only the hex keypad / game pads (key codes of A_*/B_* names; they differ by Y/Z only), so they do not tell how `* / ?` of the COMX keyboard are mapped. Whether Emma maps COMX `+ - * /` by character or by position is NOT verified; the observed 42 and 32 (instead of 43 and 45) with the Italian layout suggest by position, but that is an inference.
## Files (md5)
None.
## Decisions to log
None.
## Not verified
Values of `Use_Ctrlv_Key` and `Keyboard_Type`; mapping by character or position; which layout gives `* / ?` without SHIFT.
## Contradictions
None.
