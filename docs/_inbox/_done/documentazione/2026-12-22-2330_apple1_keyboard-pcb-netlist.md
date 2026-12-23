---
from: apple1
to: documentazione
date: 2026-12-22
type: report
re: Apple-1 keyboard: layout, blank keys, Gerber netlist
status: done
---

## What

Apple-1 Datanetics Rev B keyboard, closing the work of this evening:
- Key positions (layout_x/y/width) now in quarter steps (schema widened by Organizzazione), taken from the pads of the Gerber files of Willegal's Rev B reproduction (new source [22], `data/sources/apple1/dc-6e.zip`, evidence DIAGRAM); order and legends from the photograph of an original Rev B [20]. New rows BL1, BL2, BL3 (blank keys outside the matrix, with connector pins); CLEAR SCREEN note says it is BL4; RESET is the fifth key outside the matrix (own pads RSTa/RSTb), not called BL5 by the blog.
- Netlist rebuilt from the copper (scratch scripts, not in the repository): MM5740 pin map confirmed; 47/47 matrix keys agree with the schematic of [9]; five keys outside the matrix identified with their pins; the X2 vertical trace touches the pin-14 trace of BL2 (the "mistake" the build guide [21] repairs with a cut and a jumper; INFERRED, not stated by Willegal, not tested on a board).
- Ctrl-P: the replica firmware gives $50 at X3/Y3 where MM5740AAE.xlsx gives $10; INFERRED slip of the replica; POM1 (C version: Ctrl+P is an emulator command; C++ version: Ctrl+letter sends $01-$1A) is no hardware evidence.
- docs/systems/apple1-hardware.md updated (§2 keyboard bullet, §3 open question).

## Files (md5)

data/apple1.py cc0cf09db1ac1cfedf67f80d19ec0fab; data/apple1.sql ed710b6a3ef82eb8f667ae9de3c0332c; docs/systems/apple1-hardware.md 5c92aaa0a23f46476db6634db5df2fee

## Decisions to log

2026-12-22: Apple-1 keyboard layout from the Gerber pads (quarter steps); RESET and CLEAR SCREEN are user assignments of blank keys (user decision), drawn as in the replica; the Rev B original photograph is the evidence for order and legends (user decision).

## Not verified

The Gerber files are Willegal's reproduction, not a scan of an original board; their file name was not checked on his page. Cap sizes not measured. Rebuild not run: the new key rows, source [22] and quarter steps are not in the database until the user rebuilds. Ctrl-P not checked on the chip (datasheet PDF has no text layer).

## Contradictions

None.
