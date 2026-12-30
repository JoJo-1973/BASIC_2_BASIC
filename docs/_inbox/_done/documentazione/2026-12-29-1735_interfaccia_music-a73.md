---
from: interfaccia
to: documentazione
date: 2026-12-29
type: info
re: Musical notes panel (A73)
status: done
---

## What

Panel Musical notes of the dialect page redesigned (rule A73 in `docs/site/style-optional-panels.md`): rule block (formula, clock, ranges, circle and sources), columns Note (international name and MIDI), generating values (header from `musical_note_rule.value_labels`), Equal (Hz), frequency or PAL and NTSC with the difference in percent, Notes, Ev. Checked on a scratch build of COMX-35 V1.04 with columns added by hand to the scratch copy; the real database was not rebuilt. Test `check_music_notes` passes.

Files (md5): `build_site.py` 2ba17887b2bcff19c4094047d16c837c; `templates/dialect.html` 7380ad16862fc251721fa1a4b55cd1e3; `static/style.css` f5c18d53894e35be6a16eacbaa2c7458; `tests/site_rules.py` fd8a65f1354d483b78bec824302fefb6; `docs/site/style-optional-panels.md` 8f39558e290cc21491fd4c9a7e61d8e0.

## Decisions to log

- 2026-12-29: the table of musical notes shows the international name with MIDI number (the note letter of the machine and the octave nearest to its frequency), the equal-tempered frequency (A4 = 440 Hz) and the difference of each machine frequency in percent. The macro-language panels (DRAW, PLAY) wait for a system chat to enter the data.

## Not verified

Rendering in a browser; DIVISOR rows (none in the data); the view `v_dialect_musical_note` loses the DIVISOR rows (asked of Organizzazione).

## Contradictions

None.
