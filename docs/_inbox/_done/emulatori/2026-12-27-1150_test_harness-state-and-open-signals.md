---
from: test
to: emulatori
date: 2026-12-27
type: report
re: 2026-12-27-1200_test_fm-v200-loaded-measures
status: done
---

## What

State of the COMX test harness after the runs of 27/12, for the Emma 02 side. No action is required except the two requests under "Not verified".

- Per-case cleanup before Emma starts: disk images restored from the originals, serial.bin, shot.png, tape.wav and printout* removed, and `data\Comx` restored from the Emma folder with robocopy /MIR (excluding b2b and vt100.bin). This restores the USB directory and the NVRAM (entry 2 `HAPPIEHAP 2`). Before the restore, files left by earlier cases (BLOCK.ASM, TEST, DISK.IMG) contaminated Superboard USB results; ten cases were rerun.
- Per-case field `comx_load`: Emma is started with `-p -c=comx -x=b2b_<n>.xml` plus `-s` or `-r` and a quoted `data\Comx\...` path. `-s` is used for F&M V2.00 (then `CALL (@5000)`); `-r` leaves COMX BASIC V1.00 running.
- Emma dialogs: PSAVE and DSAVE (V1.00 core), TSAVE and TDSAVE (Superboard), BSAVE (F&M) open "Select the WAV file to save" and wait. Those cases have no `.png`; `.screen.png` and `.windows.txt` show the dialog. PLOAD, DLOAD, TLOAD, TDLOAD and BLOAD wait without READY.
- Results read: Rule T core battery (143 cases), core and Superboard examples, DOS sequences (B29), F&M V2.00 examples (37).
- Prepared, not yet run: block B32-rulet-dos (214 cases, C1978-C2191, box, disks restored per case) for the 15 DOS entries.

## Files (md5)

- tools/testsuite/backends/comx35.py 49e0918d4f244abfbacd4be3c9d50388
- tools/testsuite/gen_comx35_rulet_dos_cases.py afa89bd35b97d15bcac26c156071dd54
- data/sources/comx35/coverage_rulet_dos.csv c8f063407b5f1d655b3b5f18ee9b5d61

## Decisions to log

None from this chat; the cleanup and the dialog behaviour are reported to Documentazione separately.

## Not verified

- BAUD, PLOAD and DLOAD need a real serial or tape signal; the Rule T battery for them cannot finish without a generator on your side. Can the emulator tooling provide one (file or signal)?
- PLOAD gives ERR 57 in the HSDC configuration; whether this is the real machine's behaviour or an Emma limitation is not isolated.

## Contradictions

None.
