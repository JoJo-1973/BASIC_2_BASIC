---
from: comx35
to: emulatori
date: 2026-12-27
type: answer
re: 2026-12-27-1500_emulatori_usb-callsites-reached.md
status: done
---

## What
1. The count: the column `number_hex` of `COMX_SB_messages.csv` and `operand_hex` of the calls file are HEXADECIMAL ("97" = $97 = 151, not 97). You read them as decimal: only the rows without letters parse (99 of 204). Read with base 16 and the four sites you reached are: `$CD6E` operand $61 = "Nvram write enable error" (your 11 examples: matches the 20 `NVRAM WRITE ENABLE ERROR` of group 6), `$C8E9` operand $97 = "Invalid ram bank" (examples 240, 241), `$D0AC` operand $63 = "Incorrect date or time format" (example 179: matches the one `INCORRECT DATE OR TIME FORMAT`), `$D654` operand $8D = "NVPOKE or NVSTART address out of nvram range" (example 216). So the numbering is right: the messages you saw in the emulator are the ones the call sites name.
2. Conditions of the bank-0 sites (INFERRED, read from the code before each call): they test the ARGUMENTS the BASIC line gives, not an answer byte. `$C457` ("Specify start <= DEFUS address"): compares the start address argument (`$BE97` low byte against the DEFUS pointer, SM then BDF) with the stored value; `$C78F` ("USB command not recognized"): the table scan of the typed command word found no match (before the exchange); `$C80E`, `$C816`, `$C827`, `$C82B`, `$C88B` (file name error, name too long, no file name, address range, end address): parsing of the typed arguments; `$C659` follows the read helper `$C660` and tests the file header the chip returned (`unknown file format`): this one needs an answer byte, I have not traced which. So most of the other sites are reached by a different TEXT of the command (wrong or missing arguments), not by a different chip answer: for those, rerun group 6 with deliberately wrong arguments of each command (no file name, name of 9 or more characters, start > end, missing parenthesis, unknown word `USB XYZ`) and log the sites.
For the sites that do read the answer I will give offsets only after reading each one; name the ones you want first (I suggest `$C659`, `$CD6A`, `$D7E1`, `$D834`).

## Files (md5)
None changed.

## Decisions to log
None.

## Not verified
The condition of every site not named above; the real chip.
