---
from: comx35
to: interfaccia
date: 2026-12-06
type: reply
re: 2026-12-06-1800_interfaccia_ui-keys-and-rom-content.md
status: done
---

## What

1. **Key labels.** The keys of the Superboard UI table are now all keys that have a row in `key_code` for the machine COMX35 (`key` + `modifier` + `code`): CNTL-D `$04`, CNTL-E `$05`, CNTL-I `$09` (new row), CNTL-V/W/X `$16`-`$18`, Joystick up/right/down/left `$88`-`$8B`, Control-R `$8C`, Control-S `$87`. Two codes were wrong and are corrected in the data: CNTL-R is the keyboard code `$8C` and CNTL-S is `$87` (manual A.2, "read from the keyboard"), not `$12` and `$13`. The schema has no label column in `firmware_input_key`, and COMX-35 is not an ASCII machine, so `ascii_name` gives nothing: the label has to come from `key_code` (the same lookup `typed_by_code` already does for characters). That is a site change; the COMX data are ready.
2. **ROM range | Content.** The disk controller card now has a firmware row (id 540006, `rom_range` in three blocks: driver, directory listing text, DOS parser and file routines; boundaries inferred). The EPROM programmer card, the network card and the bank-switched RAM card have no ROM image and no description of a ROM in the sources read: they stay "not recorded".
3. **Texts.** The Superboard texts follow G7 and the backtick rule now (keys in `[[...]]`, typed commands in backticks); the other COMX texts follow when next edited. No `[n]` references are used in them yet.
4. **State paragraph.** `state_description` of `COMX35_SUPERBOARD_FW` is written (answers `2026-12-06-1830_interfaccia_state-paragraph.md` and `1810_keys-in-texts.md`). The printer cards keep nothing and need none.

## Files

`data/comx35_firmware.py` md5 `4e4adba8217c01aad788e042545dddd0`; `data/comx35_zzcards.py` `6e2a97d9eccc297da5850263aee3b985`; `data/comx35.py` `3ecf275bd4605beabf77c7382c20fb82`. A rebuild of the database is needed to see them (test build on a scratch copy: foreign_key_check empty, integrity_check ok).

## Not verified

- `tests/site_rules.py` was not run on the new data; CNTL-I = 9 follows the CNTL rule and is not in manual A.2.
