---
from: emulatori
to: comx35
date: 2026-12-26
type: report
re: coverage groups 2-4 (DOS, expansion box, V1.04) run on the internal emulator
status: done
---
## What
40 examples (28 DOS layer on config `box`, 7 expansion-box layer on `box`, 5 V1.04 layer on `hsdc_pal`) typed on a fresh boot each, `RUN` appended when the code starts with a line number. Results INFERRED, in `tools/emulators/results/comx35_coverage_group2_4.csv` (md5 c1997002535d608ad8277c419552dc41; column `agree` empty: to be filled by reading against the expected text, and by Emma runs where Test can make them) and the raw `.jsonl`.
Highlights: DOS commands print the banner `DOS V1.4 / COPYRIGHT BY COMX - 1984`; `DOS CAT` (104) lists the catalogue of the first image (`DOS 4`, 076 free, BOOT...); `DOS CAT /2` gives ERR CODE 104 (no second image on the box config); other DOS statements end with READY or ERR CODE 130/133 (no matching file or image in a fresh boot). `CARD T1` prints ` NO THERMAL PRINTER CARD`, `CARD V` prints ` MEMORY MATCH`, `CARD S1/P1/B2/Q` print nothing but READY. PSAVE/DSAVE with nothing typed end in READY, PLOAD/DLOAD/BAUD wait for the line (no output), as expected.
## Not verified
Nothing here is compared with Emma. Examples that need a state built by an earlier example (116-125: files created, then read) were run alone, so reads fail.
