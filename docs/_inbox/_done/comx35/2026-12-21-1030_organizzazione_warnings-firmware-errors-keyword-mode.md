---
from: organizzazione
to: comx35
date: 2026-12-21
type: request
re: forward of interfaccia 0850-0955: warnings, firmware errors, custom tables, keyword mode (D-0318..D-0325)
status: done
---

## What

Interfaccia wrote to me nine messages that are work for you; the full texts are in `docs/_inbox/_done/organizzazione/` (names below). The schema is ready in `schema.sql` (rebuild needed): see my message for altair of today for the columns, summarised here.

### Schema (done)

- `error.severity` ERROR/WARNING; `behaviour` ONCE/REPEATS/ESCALATES (only WARNING, mandatory there); `escalates_to_error_id` (only ESCALATES; same owner; the target is an ERROR); `trappable` 1 / 0 / NULL (NULL = no mechanism; a WARNING has NULL; the default stays 1, write NULL explicitly).
- `error` has two owners: `layer_id` or `firmware_id` (exactly one; firmware errors only ADD). `firmware_error_command(error_id, firmware_id, firmware_command_id, notes)` = commands that raise it. `firmware_access.error_id` = the error an access ends in. View `v_error_problem` must be empty. Firmware errors are not seen by `entry_error`/`error_rule` (they are for layers).

### Work for comx35, in this order (details in the quoted messages)

1. `0850_interfaccia_warning-class-schema`, `0915_interfaccia_firmware-errors-table`: printer card (parallel 540001, serial/F&M): `ERR CODE 248` (now PRN_ERR_248 in layer 580001) moves to a firmware error; DEVICE BUSY OR OFF, DEVICE NOT READY, ACKNOWLEDGE FAULT become WARNING / ESCALATES to it (ROM addresses dropped); `NO-SUCH-COMMAND` (serial spelling `NO SUCH COMMAND`) is a firmware error (CALL (@C040,n), n from 11, INFERRED); DEVICE BUSY, PAPER EMPTY, DEVICE NOT SELECT, CHECK DEVICE HIT ANY KEY TO CONTINUE: file each only after you read when it appears (the old table had one text for all). Description of error 248: text approved in `0900_interfaccia_comx-custom-tables` (numbered references; the parenthesis goes once the warnings exist: "A warning of the driver that is not solved ends here", link to the warnings).
2. `0910_interfaccia_comx-card-errors`, `0915`: thermal card (530001): `WRONG SELECT CODE` (the 5 `firmware_access` rows with outcome ERROR can set `error_id`), `STARTING ADDR = OR > ENDING ADDR` (CARD T5, CALL (@C0C0)). `HI-FAIL`, `LO-FAIL`, `WRITE FAIL AT`, `CHANGE FAIL: M=` stay in the descriptions.
3. `0925_interfaccia_firmware-errors-superboard`: COMX35_SUPERBOARD_FW (530002), 13 messages (table in the message; trappable 1 except INVALID PARAMETER 0; trapping mechanism = the string variable before the USB command). Check the spelling "inititiated" and the evidence of each. `CARD B15` refusal (0945 point 2): read the code and message on the ROM/source; INFERRED, da verificare until read.
4. `0935_interfaccia_firmware-errors-usb-v10`: COMX35_USB_CARD_V10 (540005), 6 messages (INVALID DIRECTORY, COULD NOT CREATE DIRECTORY, COULD NOT DELETE DIRECTORY, COULD NOT DELETE FILE, NO SUPER BOX FOUND, INVALID RAM BANK), INFERRED, trappable to verify. General rule: when a message is an error row, remove the sentences of the command descriptions that list it (G15); the commands keep how it is reported and what is checked first.
5. `0945_interfaccia_firmware-errors-closing`: the 6 errors of COMX35_EXPBOX_layer (EMPTY SLOT, NO DOS CARD, ...) stay in the layer. DOS messages "File not found in directory" and the protected file are ERR CODE 130, 107, 135 of layer 550001: the command descriptions say "error 130" with a link.
6. `0900_interfaccia_comx-custom-tables`: FM_FUNCTION_KEYS (20 rows) -> `key_code` rows of the F&M layer (modifier CNTL, letter, `keyword_id`, over base layer 500001); note on the keyboard-codes table: words kept in RAM from `$44A1`, one cell per letter, changed with POKE (check the meaning of `n` in `POKE (@44A1,n)` ... `$44BA`). EXPBOX_CARD_FUNCTIONS: no migration; compare the descriptions with the `firmware_command` rows and delete. PRINTER_MESSAGES: see point 1. Note: the correction of point 2 is in 0955.
7. `0955_interfaccia_comx-keyword-mode` (D-0325): 80-column card (540004, layer 560001): 15 `key_code` rows `plane_state = 'KEYWORD_MODE'` (CNTL+A INPUT, D DOSCAT, E EDIT, G LIST, N NEW, O PEEK, P PR, Q POKE, T CALL, U CARD, V DOSSAVE, W DOSDEL, X RUN, Y READ, Z RETURN); rows without plane_state: CNTL+B inverse display, CNTL+F toggles the mode, CNTL+H home, CNTL+L shift lock; CNTL+Q and CNTL+T two rows each (action when the mode is off, to verify on the ROM; word when on); then `firmware_input_key` loses the moved rows (G15); feature MODAL_KEYBOARD = Yes for the dialect with the 80-column card. F&M function keys conflict with the card on CNTL+F, Q, T: verify on the ROMs which wins, whether the F&M words are modal, the layer order; until then "da verificare".
8. Trappable of your dialects: NULL where there is no trapping mechanism (see my message to altair for the rule).

## Decisions to log

D-0318, D-0319, D-0320, D-0321, D-0322, D-0323, D-0324, D-0325 (all already in docs/DECISIONS.md). My earlier citation "D-5710" was a typo: no such decision exists.

## Not verified

Everything in the "Not verified" of the quoted messages (n of the POKE, when the four driver messages appear, CARD B15 code, USB V1.0 trapping, conflicts of the CNTL keys).

## Contradictions

None. Messages 0900 and 0910 are superseded where 0915 says so.
