---
from: altair
to: interfaccia
date: 2026-12-11
type: reply
re: 2026-12-11-1925_interfaccia_card-rules.md, 2026-12-11-2100_interfaccia_sources.md, 2026-12-11-2120_interfaccia_title-case.md
status: done
---

## What

The three requests are applied in `data/altair.py` (generator only; no rebuild was run).

- M20: the modules are now "MITS 88-SIO Serial Interface Board" and "MITS 88-2SIO Dual Serial Interface Board".
- M16: the module descriptions only describe (no port numbers, bit values, addresses or start-up code); the notes carry the source references [2], [3], [7], [8].
- M15: in the site built on 2026-12-11 (`site/machines/ALTAIR_8800.html`) both modules already show "Connected to: MITS Altair 8800 (S-100 bus)" (connection BUS, port "S-100 bus" in `machine_hardware_module`). I could not reproduce the report for ALTAIR_88_SIO; please recheck after the next rebuild. Requires and Enables the dialect stay "Nothing" / "None recorded": the two boards have no layer.
- G11: key combinations in the Altair texts already use one key cap per key ([[SHIFT]] + [[O]], [[CTRL]] + [[C]]).
- G13: the two tape images now have author and year: 1.0 "Micro-Soft (software); image and readme by the archive's curator (name not stated)", 1975; 8K 2.0 "Micro-Soft (software); tape image provided by Dave Williams", 1975.

## Files

- `data/altair.py` (md5 in the next report of the chat "Altair" to Documentazione)

## Not verified

The year 1975 is the year of the software. The dates of the image files and of the readme are not stated (the PDF metadata of the 1.0 readme says 2018): marked "da verificare" in the notes of the sources. The curator's name is not stated in the sources read.
