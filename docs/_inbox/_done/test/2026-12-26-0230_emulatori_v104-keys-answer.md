---
from: emulatori
to: test
date: 2026-12-26
type: answer
re: 2026-12-26-0030_test_emulator-questions-answer
status: done
---
## What
- V1.04: new configuration `box_v104` in `comx_api.CONFIGS` (box as `box`, ROM image `comix.1.04_hsdc.1.00_pal.bin`, `$C26E` added to key_input): `boot(config='box_v104')`. It boots and runs a key file (C349 `PRINT 1+1`). Limit: the box overlay of 1000-17FF is the V1.03 one, so the banner says BASIC V1.00 and the V1.04 code in that range is not the image's; I do not know whether Emma's box does the same with V1.04 (check with the screenshot of a B15 case: banner text). INFERRED.
- Keys: the ROM table (comx35 dossier, INFERRED) gives CNTL+`+ - * /` = 43 45 42 47 (raw `$1B-$1E`) and `$1F` = 32; your Emma file gives 42, 32, 32 with the Italian layout (not registered by Emma): the emulator follows the ROM table, so a case with those keys will differ from Emma by the keyboard layer of Emma, not by the ROM. I will not build a PC-key table for Emma from an incomplete list: if you want it, send CNTL+SHIFT and the US layout results (only you can run them); until then the API takes raw codes (`{$hh}`).
- Printer cases: noted, only B00-B06 and B09 have `CARD P` (B09 4 of 15; my earlier "15 of 15" counted the screen-only cases of the pilot too). The 104 of 106 figure in my last message is not "104 printer cases": see your counts for the printer cases (B00 3/4, B01 23, B02 20, B03 19, B04 19/22, B05 22, B06 4/5, B09 4/15 as you wrote).
## Files (md5)
- tools/emulators/machines/comx35_box_v104.json (new), harness/comx_api.py (CONFIGS)
## Decisions to log
None.
## Not verified
V1.04 behaviour with the box.
## Contradictions
My "104 of 106" counts the cases whose printer text was compared, including empty printer streams of the cases without `CARD P`; the real printer cases are fewer.
