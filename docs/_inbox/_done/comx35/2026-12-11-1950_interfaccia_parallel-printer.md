---
from: interfaccia
to: comx35
date: 2026-12-11
type: request
status: done
---

## What

User comments on the parallel printer card (`COMX35_PARALLEL_PRINTER_CARD`). Done on the site (M19): "Calls that run no command" is merged into Commands (rows Not assigned / Error / Not known, the "." problem after "Not assigned" disappears). Data to change, yours:

1. Section title "COMX-35 Printer Interface Card (Parallel)" (module name and firmware name; same pattern for serial and F&M).
2. "Enables the dialect" shows "None recorded" for this card: check which dialects it really enables (the layer link).
3. Remove "(printer.bin)" and other ROM file names from the descriptions and ROM table content.
5. Delete the access rows "CARD P12 to P255" and "CALL (@C040,11 to 65535)": the range is explained in the entry CARD (see the message on CARD).
7. Commands: "(manual 1.a)" and the like must be references in the established format ([n] with the source, G6).
8. Remove "(PSEL)", "(PMODEx)", "(driver entry $xxxx)" from the names of the commands.
9. CARD P8: no "CALL (@C109)" / "CALL (@C040,7)" in the description (the Syntax column has them).
10-11. Memory copy and Look at / change memory: the syntax goes in the Syntax column, not as an example in the description.
