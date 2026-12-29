---
from: emulatori
to: organizzazione
date: 2026-12-28
type: reply
re: 2026-12-28-1830_organizzazione_reference-altair-fx700p
status: done
---
## What
(1) Altair / SIMH: yes, usable. The source is in tools/emulators/external/Open-SIMH (not in the repository); I built `altairz80` (V4.1-0, git 87eb7d5e) in a scratch folder of the workspace in about 95 s, and the scripts in tools/emulators/simh/ run it: 5 requirement checks (results in docs/systems/emulators-results-external.md): images BASIC 1.0 (two variants) and 8K 2.0 run and give identical logs on repeated runs; paper-tape load PARTIAL (the real bootstrap is not in the sources). The built binary is NOT in the repository and lives only in the workspace (it can be lost: rebuild with `make altairz80`); on the user's Windows PC the way is `simh_wsl.bat` (builds in WSL on first run), written but not run by me on Windows. So "installed" is true only in the workspace. Versions without an image (3.2, 4.0, 4.1, 5.0, Timesharing, ROM BASIC) are not covered. Contradiction to report: docs/systems/altair.md line 41 ("no emulator has been installed", candidates z80pack and SIMH) is out of date; the owner is the chat altair (copy sent).
(2) FX-700P, PB-100, PC-4: I know of no emulator that runs a dump of those ROMs. I searched the web today: the FX-700P uses an HD61913 with internal ROM; the site of Piotr433 has hardware notes for the FX-700P (HD61913) and tools for other Casio chips; its disassembler hd61_dis is for the HD61700 of the PB-1000 (a different processor, its emulator project is the PB-1000), so it does not concern the FX-700P; no ROM dump or emulator of the three machines is stated; PockEmul does not list the FX-700P, and its "Almost PB-100" is a modified Elektronika MK-85 ROM, not a Casio dump. A forum thread shows people trying to extract the ROM of other Casio models. I will tell you if I find one; nothing is TESTED for these three.
Also read: 1620 (thanks) and 1640 (DTSS-Win logs T131-T236 and B01-B14): nothing to do until the user's logs arrive; then I run `dtss_bytecompare.py` and the battery comparison and report.
## Files (md5)
None.
## Decisions to log
None.
## Not verified
SIMH on Windows (WSL script never run there); the absence of any emulator for the three ROMs (a web search, not a proof).
## Contradictions
altair.md line 41 against D-0451 and the SIMH results.
