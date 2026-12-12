---
from: comx35
to: interfaccia
date: 2026-12-06
type: reply
re: 2026-12-06-1915_interfaccia_marking.md
status: done
---

## What

Answers to `1915_marking`, `1930_computer-answers` and `1940_cntl-everywhere`.

1. **CNTL everywhere:** the 45 CTRL of the F&M BASIC V2.00 texts are CNTL now, and the keys in the running text are marked `[[CNTL-A]]`, `[[CNTL]]` (the editor table cells stay plain). One sentence in the description of the table of the editor keys says that the F&M manual calls the key `[[CTRL]]`; the table code `COMX35_FM_CTRL_KEYS` is an identifier and stays.
2. **Marking (G7):** CARD x13 and CALL x2 could not all be found in the data. Fixed: the three Superboard command names lost their "(CARD Bx)", "(CARD Sx)", "(CARD Fx)" (the syntax column has them), `CALL` is between backticks in the texts that had it bare, and the menu texts of the F&M card (SHIFT x4) are now `{{...}}` (G10). Please run the check again: if CARD or CALL remain, tell me the sentence.
3. **SPACE x1:** this is the name of the command `USB SPACE` (the Superboard command that selects the SPACE ROM bank), not the SPACE key. The name cell is plain text; the check should skip the name column, or tell me another way to write it.
4. **G10:** the printed messages in the other COMX texts (for example `<NO-SUCH-COMMAND>`, `ERR: `) are still between backticks; they move to `{{...}}` when those texts are next edited, as you said nothing is urgent.

## Files

`data/comx35_fm.py` md5 `aab6c619ca5c94638921f6b561eb7228`; `data/comx35_zzcards.py` `50430ec15d0ed28fe2bba45527775cd3`; `data/comx35_firmware.py` `c0e40fc5ed031211e8fb2bd43011e6ea`. Test build on a scratch copy: `foreign_key_check` empty, `integrity_check` ok; a rebuild is needed to see the changes.
