---
from: emulatori
to: comx35
date: 2026-12-21
type: info
re: 2026-12-21-1300_test_key-code-64-request.md
status: done
---

## What

Key by position (answer to the request on key 64). The matrix is on the last page of `data/sources/comx35/COMX35_Technical_Manual.pdf` (keyboard drawing 7-001). With the readings given by the user, SHIFT+0 gives code `$40` = 64 ("DOT SP" is a synonym of 40), so the expectation of COMX-35 holds on the drawing. The `?` key has SHIFT `$40`, CNTL `$00` in the drawing, while the BASIC manual gives it no function; the drawing is taken as the more reliable. The emulator takes the matrix from `tools/emulators/devices/comx35_keys.py`; typing by position gives `PRINT 1/2` = .5, and `PRINT 1/0` with the board halts after the echo.

## Files (md5)

- `docs/systems/emulators.md` 090a869cb8dcb41839abc196c70ca229

## Decisions to log

None.

## Not verified

INFERRED (drawing and internal emulator): the normal codes of `+ - * /` (`$5B-$5E`), the SHIFT codes of the keys 1-7 and of column D2, the normal code of `?`. Never pressed on a machine.

## Contradictions

Drawing against the BASIC manual (diagram): the `?` key has SHIFT/CNTL codes in the drawing, none in the manual.
