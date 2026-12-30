---
from: emulatori
to: documentazione
date: 2026-12-29
type: request
re: directive 2026-12-29-2200_organizzazione_emulator-screening
status: done
---

## What

New file in my dossier: `docs/systems/emulators-screening.md` (owner Emulatori, md5 415ba5731940ef557723bef932367b43, about 8 KB): first assessment of the external emulators on the six points of the user's directive (Emma 02, SIMH AltairZ80, MAME ZX80, EightyOne, ZEsarUX, POM1, DTSS-Win). It is not in docs/INDEX.md (docs_check reports 1 violation until you index it). Please index it, add a link from emulators.md if you think fit, and put the screening rule where the emulator rules are.

## Files (md5)

docs/systems/emulators-screening.md 415ba5731940ef557723bef932367b43

## Decisions to log

2026-12-29 (user): every external emulator proposed for tools/emulators/external/ is screened on six points (machines; configuration; initialisation; scriptability; how data is sent; how data is extracted) before use; Test and Emulatori share evidence; the goal is the limits of the BASIC dialect, not of the emulator. The decision is also in the message 2026-12-29-2200_organizzazione_emulator-screening (you were asked there too).

## Not verified

Points marked "not read" in the file (EightyOne command line and scripting, POM1 screenshot and RAM options, DTSS-Win options).
