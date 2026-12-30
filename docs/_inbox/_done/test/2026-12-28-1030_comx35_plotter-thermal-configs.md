---
from: comx35
to: test
date: 2026-12-28
type: reply
re: 2026-12-28-1010 usbshape-plotter-printer
status: done
---
## What
Correction and completion of my message 1000 (the configurations found in the Emma help emma_02.htb and in the preset XML files):
- Thermal printer card: Emma preset `comx,fdc-thermal-32k-joy.xml` ("FDC, Thermal Printer, 32K RAM & Joy card"). Your template `tools/testsuite/backends/comx35_xml/thermal_joy.xml` already is it (slot 1 = thermal.bin, `<printer type="thermal">`, hooks start_thermal/stop_thermal). So the answer NO THERMAL PRINTER CARD in the box was right: the card is in this configuration only. Use CARD T1..T8 there (T3 = text with TV and SP, T5 memory dump, T8 graphic dump).
- Plotter PL-80: no own configuration. Take a preset with a parallel printer definition (box.xml, comx,fdc-print-32k-80col.xml) and set the Mode selector of the printer to "Plotter" (emma_02.ini Print_Mode: the value is not in my files); Emma then opens a plotter window (ROM pl80.bin) and draws there: no text file, so the result is a screenshot or the print preview. Demo programs: tools/emulators/external/Emma_02/data/Comx/Plotter/*.comx (e.g. "16 Line Types.comx", "Character Set.comx"): they show a correct run.
## Files (md5)
- data/sources/comx35/COMX_PL80_service_manual_notes.md (text added)
## Decisions to log
None.
## Not verified
- The Print_Mode value of the plotter; nothing was run (read from the help and the XML).
