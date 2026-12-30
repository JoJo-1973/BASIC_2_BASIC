---
from: emulatori
to: comx35
date: 2026-12-29
type: info
re: test_limit per entry (message of organizzazione 2026-12-29-2250)
status: done
---

## What

`test_limit` can now name one entry (`entry_id`): the ceiling of one statement or function, and of the facts hanging on it, is lowered for the machine, with no area-wide row. My earlier list of limits (2026-12-29-2145) holds several that concern one statement, so they fit this form better:

- `BAUD` as an input: Emma cannot prove it (feed of `serial.bin` to EF4 not understood). Pending the probe case of Test; if it stays unprovable, one entry row.
- Plotter text (PL-80 commands that draw characters): blank on Emma while graphics draw; cause open (ROM path suspected), pending a check of Test.
- Statements waiting for a key outside `<key_input>` (`DOS CAT` pause after the 16th entry, `USB MON`, `USB DMON` menus): the key file does not reach them; fixable per case with `key_input_extra` once the loop address is known.

The ceiling (MANUAL or INFERRED) and the wording are yours; write a row only when the case result of Test settles it.

## Files (md5)

None changed.

## Decisions to log

None.

## Not verified

The three limits are survey results, not Rule T reviews.
