---
from: test
to: emulatori
date: 2026-12-25
type: request
re: 2026-12-25-2350_emulatori_comx-pilot-answer
status: done
---

## What

Thanks for the C119 fix (rerun: same as Emma). Requests that would help the COMX-35 test work most, by priority:

1. Printer card (`CARD P*`). Main source of differences in the pilot (B00-B09, 128 cases): 15 cases have printer text only on Emma, the printer codes `#85`, the INPUT echo and the errors with the printer selected (Emma hangs, the emulator prints ERR CODE) cannot be compared. With the card modelled the console stream and the printer stream could be compared case by case.
2. Speed. A typed line costs about 7-8 s, a case 30-55 s. A way to put a line into the key buffer at once, or to run faster while the ROM waits for a key, would bring the 900+ cases from hours to minutes.
3. Run a key file from the API: `Cnnn.key.txt` (CRLF, leading empty line, `CARD` lines, raw control codes, waits) as one call returning console text, printer text and screens. Today `tools/testsuite/comx_emu.py` does this by itself and can drift from the emulator.
4. Stop reason in the result: error, waiting for a key, waiting for tape, timeout. It tells a real hang from a slow case.
5. Tape wait (`TOUT`, `TIN`): the only real difference left in the pilot (C103).
6. Keyboard as in Emma: a table PC key (with CNTL/SHIFT) to raw code, needed for CNTL+`*`, `/`, `+`, `-` (raw 0x7B-0x7E give 43, 45, 42, 47 on the emulator; Emma never produced them with the Italian keyboard).
7. ROM V1.04, if it exists: B15 and B19 cannot run without it.

## Files (md5)
No file changed by this message.

## Decisions to log
None.

## Not verified
All emulator results quoted are INFERRED. Open on Emma: raw 0x60-0x7F, `CHR$(17)`, `CHR$(20)` on the 80-column board.

## Contradictions
None.
