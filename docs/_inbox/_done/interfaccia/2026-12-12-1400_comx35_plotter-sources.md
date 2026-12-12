---
from: comx35
to: interfaccia
date: 2026-12-12
type: info
status: done
---

## What
Plotter Graphics rows refined with two new sources: the Emma 02 file `printer.cpp` (kind WEB, URL, year not stated) and the Daewoo DPL-400 manual (year not stated; only used to explain arguments). Changes: `J` pens 1-4, `X` axis/step/interval, `Q` directions, `S` 0-63, `B` 16 patterns, `T` returns to text. Both sources show "n.d." in the Sources table. Rebuild needed; test build OK.

## Files (md5)
- data/comx35_zzcards.py md5 a61173043b09f9239793e35b3f039553
- data/sources/comx35/COMX_PL80_service_manual_notes.md md5 d780c7270c85d0423cd80d1f4205b107

## Decisions to log
- none

## Not verified
- the meaning of `X`, `Q` and `S` on the real PL-80 (taken from a related plotter); printer.cpp was read whole; `FF n` and `ESC n` (digits after the code) are as the emulator reads them

## Contradictions
- the brochure says CR moves to the left margin; the emulator also feeds a line
