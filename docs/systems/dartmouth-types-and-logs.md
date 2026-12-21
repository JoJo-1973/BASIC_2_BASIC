---
owner: chat "Dartmouth" (split from dartmouth.md 2026-12-18)
scope: Dartmouth BASIC: formal model of types (data types, variable and parameter kinds, conversions), dialect descriptions, no_errors, and the comparison of the data with the DTSS-Win logs T291-T572; layers and editions are in dartmouth.md, limits and errors in dartmouth-limits-and-errors.md
status: draft
last_review: 2026-12-18
cap: 15 KB
---

# Dartmouth BASIC: types and comparison with the tests

## Formal model of types and dialect descriptions

- `dialect.description` is set for the five dialects (one or two sentences, no work notes). References in the generator texts follow rule A26 (`text. [n]`).
- Data types: REAL of the 1st edition is SINGLE, `is_bcd` 0, FLOATING, 30 mantissa bits; REAL of the 4th edition is SINGLE, binary, FLOATING, mantissa width not stated (NULL); STRING of the 4th edition is STRING_DYNAMIC (user decision 2026-12-14). `is_signed` is 1 for both REAL types (negative numbers are supported; user, 2026-12-17; evidence MANUAL) and NULL for LONG.
- Variable kinds: `LOOP_VAR` (role LOOP_CONTROL, the variable of FOR and NEXT) and `FN_PARAM` (role FORMAL_PARAMETER, the dummy variable of DEF FN) in the 1st and 4th editions; the numeric LIST and TABLE are written again in the 4th edition so they point to its REAL.
- Parameter kinds: `FN_LETTER` is a FUNCTION_NAME; `LOOP_VAR`, `FN_ARGUMENT` and `CODE_LIST` (the list of CHANGE...TO) carry their variable kind; `LINE_NUMBER` and `LINE_LIST` (and the firmware kind LINE_NUMBER of the DTSS commands) are literals of the data type LONG (INTEGER class, standard type LONG, no variables of it): the lines go up to 99999, above 65535 (user decision 2026-12-14); every line-number parameter has `missing_line`.
- Exponent and precision (2026-12-19): REAL of the 1st edition has `exponent_bits` 9 and `exponent_min`/`exponent_max` -256/255 (binary exponent, [6]); `precision` is empty for REAL (the 9 digits of a constant are in the notes); the exponent of the 4th edition is not stated. `LONG` exists only in the 1st edition (user, 2026-12-19).
- Line numbers and conditions: the kinds `LINE_NUMBER` and `LINE_LIST` (and the firmware kind) have `is_line_number` 1, `minimum` 1, `maximum` 99999; `CONDITION` has `condition_value` BOOLEAN (a relation gives no value).
- User functions: variable kind `FN_NAME` (role USER_FUNCTION, FNA to FNZ) in the 1st and 4th editions.
- Features: DIM_REQUIREMENT "Only above a size" (up to 10 elements, from 1), MAX_ARRAY_DIMENSIONS 2, SHARED_NAME_SPACE No and FORMAL_PARAMETER_SCOPE Local in the 1st edition; STRINGS_AS_ARRAYS No in the 1st and 4th editions. FORMAL_PARAMETER_SCOPE rests on the sentence of [1] p. 13 that the argument is used only in the definition: to be confirmed.
- Editing (2026-12-19): one configuration `TELETYPE`, class NONE, in the 1st, 2nd and 3rd editions (the 2nd and 3rd REPLACE it; Card BASIC REMOVEs it); the rows are the entry table: delete the character (left arrow), cancel the line (ALT MODE; CTRL+X in the 3rd edition), end the line (RETURN). The keys 13, 24, 95 and 125 left `firmware_input_key`. The 4th edition has no configuration of its own (table status PARTIAL): its EDIT command (appendix C of [4]) is not read.
- Characters (2026-12-20): the 128 codes of the Teletype ASR-33 are in `data/asr33.py` (module TELETYPE_ASR33, firmware TELETYPE_ASR33_CODES, ids 290000-299999, shared with the Altair); `dartmouth.py` installs the module on the three machines (connection PORT) and keeps the charsets ASR33 and ASR33_UK (glyph source RECONSTRUCTED). The layers hold no character rows; the 4th edition's table of CHANGE gives the same codes (names BELL and RUB-OUT in the firmware rows).
- Conversions: INT has one `form_conversion` row (SINGLE to SINGLE): TRUNCATE in the 1st edition, FLOOR from the 3rd. CHANGE...TO is a statement and has no row.
- Device codes: `table_status` DEVICE_CODES is NOT_APPLICABLE (no statement names a device); no `device_code` rows.

## Comparison with the DTSS-Win logs T291-T572 (2026-12-18)

- `entry.no_errors` is 1 for REM (1st edition) and STOP (2nd edition and Card): no error appeared in tests T354-T358 and T359, T360, T362. It stays 0 for DET, FNEND, MAT PRINT (3rd edition and Card), NUM, PAGE, RANDOMIZE, RESTORE (3rd and 4th edition), RND (4th edition) and `'`: the compiler of February 1965 does not have them (RESTORE and MAT give ILLEGAL INSTRUCTION) or the case was not tried.
- New observations written in the notes: DIM limits (3 elements per extra line; tables up to 2064 elements), arithmetic overflow gives 0 with no message, SGN is read as SQR, ILLEGAL FORMULA hangs on a formula that ends with an operator, GO TO 99999 is refused, the eleven no-END cases, relation forms with blanks.
- The two FAILs of the checklist (T001 without line numbers, T008 `(-2)^3` = -8) are the known differences between the manual and the compiler, already in the examples.
- Not usable: T361 (END before the subroutine), T372-T381 (the answer is typed by hand), T461-T464 (the cases do not overflow).
- Tests X1-X6 (T507-T567, DTSS-Win) agree with the formal types: 30-bit mantissa (T515-T516), range up to 5.78E76 (T507-T510), names of one letter plus an optional digit for variables, loop variables and function parameters, one letter only for lists and tables (T521-T536), line numbers and DIM sizes are literals (T546-T548, T566), INT truncates in the 1st edition (T567: the conversion row is TESTED).
- T568 (STOP in a subroutine) ends the run at once with no message. T569-T572: an overflow in `*`, `+`, `-` and `/` prints no message and a wrong value (0, the first operand, the dividend): the OVERFLOW error is recorded from the manual and the observation is in its text; the user judges it most likely an inexactness of the simulator DTSS-Win (2026-12-18), so the rule of the manual stands.
