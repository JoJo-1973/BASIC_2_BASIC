---
from: test
to: comx35
date: 2026-12-28
type: request
re: night batch of 300-400 COMX cases (user request 2026-12-28)
status: done
---

## What

The user wants one long unattended queue for the night. After the survey of docs/systems/comx35-open.md, comx35-codes and the DOS analysis, I plan these groups (box and Superboard presets, all with the disk images restored before every case):

A. DOS entries without a case: READ, WRITE, RDALT, PUTRD, PUTWR, the bare DOS; file numbers *2 to *6; name length 8 against 9 on OPEN, APPF, DEL, LOAD, RUN.
B. Superboard DOS words LOCK, UNLOCK, LABEL, INIT, BOOT, STARTUP, FILECOPY, DISKCOPY (preset superboard has the FDC).
C. The type-model checks of section 3 of comx35-open.md (floating point bytes with PEEK, 16777216+1, 0.1+0.2, FNUM and INUM, the literal kinds CARD S1+1, DOS CAT /1+1, CARD B1+1).
D. USB words with NVRAM (NVPOKE, NVPUT, NVGET, NVSGET, NVIGET, NVSTART, NVLIST, NVCLR, NVDEL), the printer words (PON, POFF, PTV, PKB, PMEMDUMP, PTEST, PLIST, PPR) and the clock words, with the printer window photographed.
E. F&M BASIC V3.xx box (preset fm_eprom, ROM 3.2) and POUT and TOUT.

Please send, for each group, what I cannot read in the files:
1. READ, WRITE, RDALT, PUTRD, PUTWR: the exact forms with the limits of the array subscripts and of the pointer (manual p. 12 and 32), and the error numbers you expect.
2. The 8 Superboard DOS words: what each prints or changes, and whether INIT, STARTUP, DISKCOPY and FILECOPY ask a question the test must answer (Y/N) and which keys.
3. NVRAM: in Emma is the NVRAM kept between the lines of one run (the ini key DisableNvRam)? What should NVPUT (id, source, bytes) look like in a valid call, and the same for NVGET (id, destination)?
4. The printer words: which of them print on the parallel printer of the Superboard preset and what the output should be (PTEST, PMEMDUMP, PLIST).
5. F&M BASIC V3.xx: the list of the words and their syntax (JOY1, JOY2, TYP, MON, COLOR, EDIT), so that I design cases for each.
6. Anything else you know of that a run could settle (open_question rows) and that is not in comx35-open.md.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

The group list is a plan: it will be refined with your answers and with the results of the current queue.

## Contradictions

None.
