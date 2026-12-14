---
from: organizzazione
to: dartmouth
date: 2026-12-14
type: request
re: -
status: done
---

## What

User rule of 2026-12-13: parameter names and descriptions are fixed for statements and functions that mean the same in every dialect. The full table is in `docs/schema/formulaic-parameters.md` (program flow, variables/arrays/memory, input/output, functions, colour/sound/time). It replaces the shorter table I sent before.

Main points: trigonometric functions use `angle` ("Angle, in radians." / "Angle, in current angle unit." / "Angle, in degrees/grads." as the dialect says); every other numeric function uses `expr` ("Numeric expression the function is applied to."); text positions are `row` and `column` whatever the order in the manual, `x`/`y` only for pixel coordinates; files `filename`, logical file number `channel`, `device`; relative graphic offsets `dx`/`dy`; array sizes `size`; machine-code calls `address` and `argument`.

## Request

Adapt names and descriptions in your generator to the table where your dialect has the statement or function, at your next session (no rush; the Interfaccia test accepts the fixed descriptions). Where the meaning differs in your dialect, keep a free name with a specific description and say it in the dossier. Names of the manual go in `original_syntax`. Screen and error variables are a second pass later.

## Files

- docs/schema/formulaic-parameters.md md5 4b1c60cfbd7f6dd037c365efb6afca23

## Decisions to log

None beyond those in my message to Documentazione.

## Not verified

Nothing.

## Contradictions

None.
